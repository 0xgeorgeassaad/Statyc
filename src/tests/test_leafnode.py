import unittest

from statyc.leafnode import LeafNode


class TestLeafNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
    
    def test_to_html_with_tag_and_props(self):
        node = LeafNode(
            "a",
            "Click me",
            {"href": "https://example.com"}
        )

        self.assertEqual(
            node.to_html(),
            '<a href="https://example.com">Click me</a>'
        )

    def test_to_html_no_tag_returns_value(self):
        node = LeafNode(None, "Just text")

        self.assertEqual(node.to_html(), "Just text")

    def test_to_html_empty_value_raises(self):
        node = LeafNode("p", "")

        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_none_value_raises(self):
        node = LeafNode("p", None)

        with self.assertRaises(ValueError):
            node.to_html()

    def test_repr(self):
        node = LeafNode(
            "p",
            "Hello",
            {"class": "text"}
        )

        self.assertEqual(
            repr(node),
            "LeafNode(p, Hello, {'class': 'text'})"
        )


if __name__ == "__main__":
    unittest.main()
