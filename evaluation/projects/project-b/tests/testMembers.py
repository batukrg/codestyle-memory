import contextlib
import io
import unittest

import members
import storage


class TestMembers(unittest.TestCase):
    def setUp(self):
        # one member
        self.library = storage.createLibrary()
        self.member = members.addMember(self.library, 'm1', 'Ada')

    def testAddMemberRefusesInvalidValues(self):
        # duplicate id and empty name
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(members.addMember(self.library, 'm1', 'Alan'))
            self.assertIsNone(members.addMember(self.library, 'm2', ''))
        self.assertEqual(printedText.getvalue().count('Error:'), 2)
        self.assertEqual(self.library['members'], {'m1': self.member})

    def testFindMember(self):
        # known id first, then an unknown one
        self.assertEqual(members.findMember(self.library, 'm1'), self.member)
        with contextlib.redirect_stdout(io.StringIO()) as printedText:
            self.assertIsNone(members.findMember(self.library, 'm9'))
        self.assertIn('member m9 does not exist', printedText.getvalue())
