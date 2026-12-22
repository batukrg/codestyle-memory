import contextlib
import io
import unittest

import books
import storage


class TestBooks(unittest.TestCase):
    def setUp(self):
        # one book with two copies
        self.library = storage.createLibrary()
        self.book = books.addBook(self.library, 'b1', 'Dune', 'Frank Herbert', 2)

    def testAddBookStoresRecord(self):
        # the stored record is the returned one
        self.assertEqual(self.library['books'], {'b1': self.book})
        self.assertEqual(self.book['title'], 'Dune')

    def testAddBookRefusesInvalidValues(self):
        # duplicate id, empty title and no copies
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(books.addBook(self.library, 'b1', 'Emma', 'Jane Austen', 1))
            self.assertIsNone(books.addBook(self.library, 'b2', ' ', 'Jane Austen', 1))
            self.assertIsNone(books.addBook(self.library, 'b2', 'Emma', 'Jane Austen', 0))
        self.assertEqual(printedText.getvalue().count('Error:'), 3)
        self.assertEqual(len(self.library['books']), 1)

    def testFindBook(self):
        # known id first, then an unknown one
        self.assertEqual(books.findBook(self.library, 'b1'), self.book)
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(books.findBook(self.library, 'b9'))
        self.assertIn('book b9 does not exist', printedText.getvalue())

    def testParseCopies(self):
        # text that is not a number is reported
        self.assertEqual(books.parseCopies('4'), 4)
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(books.parseCopies('many'))
        self.assertIn('many is not a valid number', printedText.getvalue())
