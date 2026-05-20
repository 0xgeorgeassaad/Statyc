import unittest
from statyc.textnode import TextNode, TextType
from statyc.split_nodes_delimiter import split_nodes_delimiter 

class TestSplitNodesDelimiter(unittest.TestCase):

    def test_single_delimiter_basic(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
        ])

    def test_multiple_nodes_input(self):
        nodes = [
            TextNode("Hello `code` world", TextType.TEXT),
            TextNode("Already bold", TextType.BOLD),
        ]

        result = split_nodes_delimiter(nodes, "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("Hello ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" world", TextType.TEXT),
            TextNode("Already bold", TextType.BOLD),
        ])

    def test_no_delimiters(self):
        node = TextNode("No special formatting here", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("No special formatting here", TextType.TEXT),
        ])

    def test_only_delimited_text(self):
        node = TextNode("`code`", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("code", TextType.CODE),
        ])

    def test_multiple_delimited_sections(self):
        node = TextNode(
            "This `a` is `b` test",
            TextType.TEXT
        )

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("This ", TextType.TEXT),
            TextNode("a", TextType.CODE),
            TextNode(" is ", TextType.TEXT),
            TextNode("b", TextType.CODE),
            TextNode(" test", TextType.TEXT),
        ])

    def test_non_text_nodes_pass_through(self):
        nodes = [
            TextNode("bold", TextType.BOLD),
            TextNode("italic", TextType.ITALIC),
        ]

        result = split_nodes_delimiter(nodes, "`", TextType.CODE)

        self.assertEqual(result, nodes)

    def test_empty_string_node(self):
        node = TextNode("", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [])

    def test_unmatched_delimiter_odd_split(self):
        # Edge case: missing closing delimiter
        node = TextNode("This is `broken code", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        # Depending on spec, typically last section stays TEXT
        self.assertEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("broken code", TextType.CODE),
        ])


if __name__ == "__main__":
    unittest.main()
