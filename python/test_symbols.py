#!/usr/bin/env python3
"""Symbols: model, parsing, tagging and writing."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import libyay as yay
from libyay import Symbol, Tagged


class Model(unittest.TestCase):
    def test_frozen(self):
        symbol = Symbol("list")
        self.assertEqual(symbol.name, "list")
        with self.assertRaises(AttributeError):
            symbol.name = "map"
        with self.assertRaises(TypeError):
            Symbol(1)

    def test_equality_and_hashing_by_name(self):
        self.assertEqual(yay.loads("(list)\n"), Symbol("list"))
        self.assertEqual(Symbol("list"), Symbol("list"))
        self.assertEqual(hash(Symbol("list")), hash(Symbol("list")))
        self.assertNotEqual(Symbol("list"), Symbol("map"))
        self.assertNotEqual(Symbol("list"), "list")
        self.assertNotEqual(Symbol("list"), Tagged("list", 1))


class Parse(unittest.TestCase):
    def test_symbol_and_suffix_tags(self):
        self.assertEqual(
            yay.loads("(a) (b) (c)\n"),
            Tagged("c", Tagged("b", Symbol("a"))),
        )

    def test_symbol_is_not_a_tagged_block(self):
        self.assertEqual(
            yay.loads("a: (list)\nb: (list)\n  - 1\n"),
            {"a": Symbol("list"), "b": Tagged("list", [1])},
        )


class Write(unittest.TestCase):
    def test_spelling_and_escapes(self):
        self.assertEqual(yay.dumps(Symbol("list")), "(list)")
        self.assertEqual(yay.dumps(Symbol("a)b\\c")), "(a\\)b\\\\c)")
        self.assertEqual(yay.dumps(Symbol("")), "()")

    def test_round_trip(self):
        values = [
            Symbol("list"),
            {"type": Symbol("record")},
            [Symbol("a"), Tagged("tag", Symbol("b"))],
            Tagged("outer", Symbol("inner")),
        ]
        for value in values:
            with self.subTest(value):
                self.assertEqual(yay.loads(yay.dumps(value) + "\n"), value)
                self.assertEqual(
                    yay.loads(yay.dumps(value, indent=False) + "\n"), value
                )

    def test_lone_surrogate_is_refused(self):
        with self.assertRaisesRegex(ValueError, "Illegal surrogate"):
            yay.dumps(Symbol("a\ud800b"))


if __name__ == "__main__":
    unittest.main()
