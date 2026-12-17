""" Tests"""
import unittest
import transform


class TestStringMethods(unittest.TestCase):
    """ Classe test"""

    def test_is_upper(self):
        """TEST: string to upper case"""
        sting = transform.to_upper_case("hello")
        self.assertEqual(sting, "HELLO")

    def test_is_lower(self):
        """TEST: string to lower case"""
        sting = transform.to_lower_case("HELLO")
        self.assertEqual(sting, "hello")

    def test_is_capitalize(self):
        """TEST: string capitalized"""
        sting = transform.to_capitalize("HELLO")
        self.assertEqual(sting, "Hello")


if __name__ == '__main__':
    unittest.main()
