"""Tests for the greet utility."""
import unittest

from greet import greet


class GreetTest(unittest.TestCase):
    def test_basic_name(self):
        self.assertEqual(greet("World"), "Hello, World!")

    def test_strips_whitespace(self):
        self.assertEqual(greet("  Ada  "), "Hello, Ada!")

    def test_empty_name_falls_back(self):
        self.assertEqual(greet(""), "Hello, there!")

    def test_whitespace_only_name_falls_back(self):
        self.assertEqual(greet("   "), "Hello, there!")


if __name__ == "__main__":
    unittest.main()
