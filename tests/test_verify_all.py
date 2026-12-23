# -*- coding: utf-8 -*-
import unittest

from approvaltests import verify_all


class VerifyAllTest(unittest.TestCase):
    def test_header_and_numbered_items(self):
        verify_all("Fruit", ["apple", "banana"])

    def test_empty_header_is_omitted(self):
        verify_all("", [1, 2])

    def test_formatter_replaces_the_line(self):
        verify_all("Prices", sorted({"tea": 2, "coffee": 3}.items()), lambda item: "%s: %d" % item)

    def test_non_ascii_unicode(self):
        verify_all(u"Cafés", [u"crème", "brûlée"])
