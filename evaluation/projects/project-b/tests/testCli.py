import contextlib
import io
import os
import tempfile
import unittest

import cli


class TestCli(unittest.TestCase):
    def setUp(self):
        # every test gets its own file
        temporaryFolder = tempfile.TemporaryDirectory()
        self.addCleanup(temporaryFolder.cleanup)
        self.filePath = os.path.join(temporaryFolder.name, 'library.json')
        self.fileOption = '--file=%s' % self.filePath

    def testCommandsShareTheFile(self):
        # a book is lent and returned late across runs
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            cli.main([self.fileOption, 'add-book', 'b1', 'Dune', 'Frank Herbert', '1'])
            cli.main([self.fileOption, 'add-member', 'm1', 'Ada'])
            cli.main([self.fileOption, '--date=2026-03-01', 'borrow', 'b1', 'm1'])
            cli.main([self.fileOption, 'books'])
            cli.main([self.fileOption, '--date=2026-03-17', 'overdue'])
            cli.main([self.fileOption, '--date=2026-03-17', 'return', 'b1', 'm1'])
            cli.main([self.fileOption, 'fines', 'm1'])
        self.assertIn('0/1 available', printedText.getvalue())
        self.assertIn('due 2026-03-15, fine 4', printedText.getvalue())
        self.assertIn('m1 owes 4', printedText.getvalue())

    def testFailedCommandReportsError(self):
        # unknown book, invalid date and invalid number
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(cli.main([self.fileOption, 'borrow', 'b1', 'm1']))
            self.assertIsNone(cli.main([self.fileOption, '--date=soon', 'books']))
            self.assertIsNone(cli.main([self.fileOption, 'add-book', 'b1', 'Dune', 'Herbert', 'x']))
        self.assertIn('Error:', printedText.getvalue())
        self.assertFalse(os.path.exists(self.filePath))
