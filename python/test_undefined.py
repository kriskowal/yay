#!/usr/bin/env python3
"""Undefined model, parsing, writing, and writer Unicode boundaries."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import libyay as yay


class UndefinedTest(unittest.TestCase):
    def test_singleton_and_null_are_distinct(self):
        self.assertIs(yay.Undefined(), yay.UNDEFINED)
        self.assertIs(yay.loads("undefined\n"), yay.UNDEFINED)
        self.assertIsNone(yay.loads("null\n"))
        self.assertIsNot(yay.UNDEFINED, None)

    def test_round_trip(self):
        value = {"present": yay.UNDEFINED}
        self.assertEqual(yay.dumps(value), "present: undefined")
        self.assertEqual(yay.loads(yay.dumps(value) + "\n"), value)

    def test_keyword_prefixed_key_is_a_key(self):
        self.assertEqual(yay.loads("undefinedfoo: 1\n"), {"undefinedfoo": 1})
        with self.assertRaisesRegex(yay.YaySyntaxError, 'Unexpected character "x"'):
            yay.loads("undefinedx\n")

    def test_lone_surrogate_string_and_key_are_refused(self):
        for value in ("a\ud800b", {"a\ud800b": 1}):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "Illegal surrogate"):
                    yay.dumps(value)


if __name__ == "__main__":
    unittest.main()
