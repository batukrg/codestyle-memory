import contextlib
import io
import os
import tempfile
import unittest

import members
import storage


class TestStorage(unittest.TestCase):
    def setUp(self):
        # the data folder does not exist yet
        temporaryFolder = tempfile.TemporaryDirectory()
        self.addCleanup(temporaryFolder.cleanup)
        self.folderPath = temporaryFolder.name
        self.filePath = os.path.join(self.folderPath, 'data', 'library.json')

    def testLoadWithoutFile(self):
        # a missing file means a new library
        self.assertEqual(storage.loadLibrary(self.filePath), storage.createLibrary())

    def testSaveAndLoad(self):
        # the loaded library equals the saved one
        library = storage.createLibrary()
        members.addMember(library, 'm1', 'Ada')
        self.assertEqual(storage.saveLibrary(library, self.filePath), self.filePath)
        self.assertTrue(os.path.isfile(self.filePath))
        self.assertEqual(storage.loadLibrary(self.filePath), library)

    def testLoadRefusesDamagedFile(self):
        damagedPath = os.path.join(self.folderPath, 'library.json')
        # broken text, wrong type and missing keys
        for content in ['{broken', '[]', '{}']:
            with open(damagedPath, 'w', encoding='utf-8') as damagedFile:
                damagedFile.write(content)
            with contextlib.redirect_stdout(io.StringIO()) as printedText:
                self.assertIsNone(storage.loadLibrary(damagedPath))
            self.assertIn('cannot read', printedText.getvalue())

    def testSaveRefusesFolder(self):
        # a folder cannot be replaced by the file
        os.makedirs(self.filePath)
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(storage.saveLibrary(storage.createLibrary(), self.filePath))
        self.assertIn('cannot write', printedText.getvalue())
