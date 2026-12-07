#For unit test
import unittest
from main import welcome

class TestApp(unittest.TestCase):
    def test_welcome(self):
        self.assertEqual(welcome(), "Welcome to First Class of DevOps")

if __name__ == "__main__":
    unittest.main()