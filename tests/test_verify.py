# -*- coding: utf-8 -*-
import io
import os
import unittest

from approvaltests import verify


class VerifyTest(unittest.TestCase):
    def setUp(self):
        base = "%s.VerifyTest.%s" % (os.path.splitext(os.path.abspath(__file__))[0], self._testMethodName)
        self.approved = base + ".approved.txt"
        self.received = base + ".received.txt"
        self.addCleanup(self.remove_files)

    def remove_files(self):
        for path in (self.approved, self.received):
            if os.path.exists(path):
                os.remove(path)

    def approve(self, data):
        with open(self.approved, "wb") as approved_file:
            approved_file.write(data)

    def read_received(self):
        with io.open(self.received, "rb") as received_file:
            return received_file.read()

    def test_match_passes_and_removes_received_file(self):
        self.approve(b"hello\n")

        verify("hello\n")

        self.assertFalse(os.path.exists(self.received))

    def test_missing_approved_file_fails_and_keeps_received_file(self):
        with self.assertRaises(AssertionError):
            verify("hello")

        self.assertEqual(b"hello", self.read_received())

    def test_mismatch_shows_paths_and_diff(self):
        self.approve(b"one\ntwo\n")

        with self.assertRaises(AssertionError) as failure:
            verify("one\nTWO\n")

        message = str(failure.exception)
        self.assertIn(self.approved, message)
        self.assertIn(self.received, message)
        self.assertIn("-two\n+TWO\n", message)

    def test_windows_line_endings_in_approved_file_match(self):
        self.approve(b"one\r\ntwo\r\n")

        verify("one\ntwo\n")

    def test_unicode_is_written_as_utf8(self):
        self.approve(u"café".encode("utf-8"))

        verify(u"café")

    def test_utf8_bytes_are_written_unchanged(self):
        self.approve(u"café".encode("utf-8"))

        verify("café")
