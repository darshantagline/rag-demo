import unittest
from ingest import count_words

class TestIngestFunctions(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(count_words(""), 0)
        self.assertEqual(count_words("Hello world"), 2)
        self.assertEqual(count_words("This is a test."), 4)
        self.assertEqual(count_words("Count the number of words in this sentence."), 8)

if __name__ == '__main__':
    unittest.main()
