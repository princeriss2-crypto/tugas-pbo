import unittest
from book import Book

class TestBook(unittest.TestCase):

    def setUp(self):
        self.book = Book("Python Programming", "John Doe", 100)

    def test_get_info(self):
        info = self.book.get_info()
        self.assertIn("Python Programming", info)
        self.assertIn("John Doe", info)

    def test_apply_discount(self):
        new_price = self.book.apply_discount(0.1)
        self.assertEqual(new_price, 90)

if __name__ == "__main__":
    unittest.main()