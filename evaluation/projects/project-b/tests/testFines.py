import contextlib
import datetime
import io
import unittest

import fines
import members
import storage


class TestFines(unittest.TestCase):
    def setUp(self):
        # one open loan
        self.loan = {'bookId': 'b1', 'memberId': 'm1', 'dueOn': '2026-03-15', 'returnedOn': None}

    def testFineGrowsUpToMaximum(self):
        # early, in time, late and very late
        self.assertEqual(fines.calculateFine(self.loan, datetime.date(2026, 3, 10)), 0)
        self.assertEqual(fines.calculateFine(self.loan, datetime.date(2026, 3, 15)), 0)
        self.assertEqual(fines.calculateFine(self.loan, datetime.date(2026, 3, 18)), 6)
        self.assertEqual(fines.calculateFine(self.loan, datetime.date(2026, 9, 1)), fines.maxFine)

    def testMemberFinesUseReturnDate(self):
        # the fine of a closed loan does not grow
        library = storage.createLibrary()
        members.addMember(library, 'm1', 'Ada')
        self.loan['returnedOn'] = '2026-03-17'
        library['loans'].append(self.loan)
        self.assertEqual(fines.calculateMemberFines(library, 'm1', datetime.date(2026, 9, 1)), 4)

    def testParseDateReportsInvalidText(self):
        # the text is repeated in the message
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(fines.parseDate('soon'))
        self.assertIn('soon is not a valid date', printedText.getvalue())
