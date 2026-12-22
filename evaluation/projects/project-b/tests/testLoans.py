import contextlib
import datetime
import io
import unittest

import books
import loans
import members
import storage


class TestLoans(unittest.TestCase):
    def setUp(self):
        # the first member holds the only copy
        self.today = datetime.date(2026, 3, 1)
        self.library = storage.createLibrary()
        self.book = books.addBook(self.library, 'b1', 'Dune', 'Frank Herbert', 1)
        members.addMember(self.library, 'm1', 'Ada')
        members.addMember(self.library, 'm2', 'Alan')
        self.loan = loans.borrowBook(self.library, 'b1', 'm1', self.today)

    def testBorrowTakesCopyFromShelf(self):
        # the due date is two weeks later
        self.assertEqual(self.loan['dueOn'], '2026-03-15')
        self.assertEqual(books.countAvailable(self.library, self.book), 0)

    def testBorrowRefusesUnavailableBook(self):
        # the last copy cannot be lent twice
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(loans.borrowBook(self.library, 'b1', 'm2', self.today))
        self.assertIn('no copy of Dune', printedText.getvalue())

    def testBorrowRefusesFourthBook(self):
        # three books are allowed
        books.addBook(self.library, 'b2', 'Emma', 'Jane Austen', 4)
        self.assertIsNotNone(loans.borrowBook(self.library, 'b2', 'm1', self.today))
        self.assertIsNotNone(loans.borrowBook(self.library, 'b2', 'm1', self.today))
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(loans.borrowBook(self.library, 'b2', 'm1', self.today))
        self.assertIn('Ada already holds 3 books', printedText.getvalue())

    def testBorrowRefusesLateMember(self):
        # the due date itself is still in time
        dueDate = datetime.date(2026, 3, 15)
        lateDate = datetime.date(2026, 3, 16)
        self.assertFalse(loans.checkMemberLate(self.library, 'm1', dueDate))
        self.assertTrue(loans.checkMemberLate(self.library, 'm1', lateDate))
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(loans.borrowBook(self.library, 'b1', 'm1', lateDate))
        self.assertIn('Ada has an overdue book', printedText.getvalue())

    def testReturnGivesFine(self):
        # three days late
        self.assertEqual(loans.returnBook(self.library, 'b1', 'm1', datetime.date(2026, 3, 18)), 6)
        self.assertEqual(books.countAvailable(self.library, self.book), 1)
        # the same book cannot be returned again
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(loans.returnBook(self.library, 'b1', 'm1', self.today))
        self.assertIn('m1 does not hold book b1', printedText.getvalue())
