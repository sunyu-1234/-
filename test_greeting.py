import unittest
from greeting import greet

class TestGreet(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("World"), "Hello, World!")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            greet("")

if __name__ == "__main__":
    unittest.main()
