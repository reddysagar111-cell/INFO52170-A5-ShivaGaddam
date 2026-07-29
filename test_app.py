import unittest
from app import greet, farewell

class TestApp(unittest.TestCase):
    def test_greet(self):
        result = greet("Shiva Gaddam")
        self.assertIn("Shiva Gaddam", result)
        self.assertIn("INFO 52170", result)

    def test_farewell(self):
        result = farewell("Shiva Gaddam")
        self.assertIn("Shiva Gaddam", result)

if __name__ == "__main__":
    unittest.main()
