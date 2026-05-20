import unittest


from statyc.extract_title import extract_title


class TestExtractTitle(unittest.TestCase):

    def test_simple_header(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_header_with_whitespace(self):
        self.assertEqual(extract_title("#   Hello World   "), "Hello World")

    def test_multiline_markdown(self):
        md = """
Some intro text

# My Title

More text
"""
        self.assertEqual(extract_title(md), "My Title")

    def test_first_h1_only(self):
        md = "# First Title\n# Second Title"
        self.assertEqual(extract_title(md), "First Title")

    def test_no_header_raises(self):
        with self.assertRaises(Exception):
            extract_title("No headers here")

    def test_header_not_at_start_of_line(self):
        md = "   # Indented Header"
        self.assertEqual(extract_title(md), "Indented Header")


if __name__ == "__main__":
    unittest.main()
