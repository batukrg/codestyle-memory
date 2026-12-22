import contextlib
import io
import os
import tempfile
import unittest

import movies
import storage


class TestMovies(unittest.TestCase):
    def setUp(self):
        # two movies, none watched
        self.library = storage.createLibrary()
        self.movie = movies.addMovie(self.library, 'Dune')
        movies.addMovie(self.library, 'Alien')

    def testAddStoresUnwatchedMovie(self):
        # outer spaces do not belong to the title
        movie = movies.addMovie(self.library, ' Heat ')
        self.assertEqual(movie, {'title': 'Heat', 'watched': False})
        self.assertEqual(len(self.library['movies']), 3)

    def testAddRefusesDuplicate(self):
        # same movie in another case, after it was watched
        movies.markWatched(self.library, 'Dune')
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(movies.addMovie(self.library, 'dune '))
        self.assertIn('Error: movie dune is already on the list', printedText.getvalue())
        self.assertEqual(len(self.library['movies']), 2)
        self.assertTrue(self.movie['watched'])

    def testAddRefusesEmptyTitle(self):
        # only spaces
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(movies.addMovie(self.library, '  '))
        self.assertIn('Error: movie title is empty', printedText.getvalue())

    def testMarkWatchedChangesOnlyOneMovie(self):
        # the other movie stays on the list
        self.assertEqual(movies.markWatched(self.library, 'Dune'), self.movie)
        self.assertTrue(self.movie['watched'])
        self.assertEqual(
            movies.listUnwatched(self.library),
            [{'title': 'Alien', 'watched': False}],
        )

    def testMarkWatchedReportsUnknownMovie(self):
        # never added
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(movies.markWatched(self.library, 'Heat'))
        self.assertIn('Error: movie Heat does not exist', printedText.getvalue())
        self.assertEqual(len(movies.listUnwatched(self.library)), 2)

    def testFormatSummaryNamesUnwatchedMovies(self):
        # one of two watched
        movies.markWatched(self.library, 'Dune')
        summary = movies.formatSummary(self.library)
        self.assertEqual(summary, 'Movies: 2, watched: 1, to watch: 1\n- Alien')

    def testFormatSummaryOfEmptyLibrary(self):
        # totals only
        summary = movies.formatSummary(storage.createLibrary())
        self.assertEqual(summary, 'Movies: 0, watched: 0, to watch: 0')


class TestStorage(unittest.TestCase):
    def setUp(self):
        # file path in a folder that is removed after the test
        temporaryFolder = tempfile.TemporaryDirectory()
        self.addCleanup(temporaryFolder.cleanup)
        self.folderPath = temporaryFolder.name
        self.filePath = os.path.join(self.folderPath, 'movies.json')

    def testSaveAndLoadKeepMovies(self):
        # one watched and one unwatched movie
        library = storage.createLibrary()
        movies.addMovie(library, 'Kış Uykusu')
        movies.addMovie(library, 'Dune')
        movies.markWatched(library, 'Dune')
        self.assertEqual(storage.saveLibrary(library, self.filePath), self.filePath)
        self.assertEqual(storage.loadLibrary(self.filePath), library)
        self.assertEqual(os.listdir(self.folderPath), ['movies.json'])

    def testLoadStartsEmptyWithoutFile(self):
        # first use
        self.assertEqual(storage.loadLibrary(self.filePath), storage.createLibrary())

    def testLoadReportsCorruptFile(self):
        # cut off JSON and bytes that are not UTF-8
        for content in (b'{"movies": ', b'\xff\xfe'):
            with open(self.filePath, 'wb') as libraryFile:
                libraryFile.write(content)
            with contextlib.redirect_stdout(io.StringIO()) as printedText:
                self.assertIsNone(storage.loadLibrary(self.filePath))
            self.assertIn('Error: file %s is corrupt' % self.filePath, printedText.getvalue())

    def testLoadRefusesWrongStructure(self):
        # valid JSON without a usable movie list
        contents = (
            '[]',
            '{}',
            '{"movies": []}',
            '{"movies": {"dune": null}}',
            '{"movies": {"dune": {"title": "Dune"}}}',
            '{"movies": {"dune": {"title": "Dune", "watched": "no"}}}',
            '{"movies": {"alien": {"title": "Dune", "watched": false}}}',
        )
        for content in contents:
            with open(self.filePath, 'w', encoding='utf-8') as libraryFile:
                libraryFile.write(content)
            with contextlib.redirect_stdout(io.StringIO()) as printedText:
                self.assertIsNone(storage.loadLibrary(self.filePath))
            self.assertIn('does not contain a valid movie list', printedText.getvalue())

    def testSaveReportsMissingFolder(self):
        # the folder of the file does not exist
        filePath = os.path.join(self.folderPath, 'missing', 'movies.json')
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(storage.saveLibrary(storage.createLibrary(), filePath))
        self.assertIn('Error: file %s cannot be written' % filePath, printedText.getvalue())


if __name__ == '__main__':
    unittest.main()
