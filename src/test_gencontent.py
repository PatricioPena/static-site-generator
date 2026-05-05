import unittest

from gencontent import extract_title


class TestHTMLNode(unittest.TestCase):
    def test1_extract_title(self):
        test = extract_title("""Some intro.\n# Title here\n More text.""")
        self.assertEqual(test
            ,
            "Title here"
        )
    def test2_extract_title (self):
        with self.assertRaises(Exception):
            extract_title("no header here")
if __name__ == "__main__":
    unittest.main()