import unittest

from statyc.htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):

    def test_props_to_html_multiple_props(self):
        node = HTMLNode(
            tag="a",
            value="Click me",
            props={
                "href": "https://example.com",
                "target": "_blank",
            },
        )

        self.assertEqual(
            node.props_to_html(),
            ' href="https://example.com" target="_blank"'
        )

    def test_props_to_html_single_prop(self):
        node = HTMLNode(
            tag="p",
            value="Hello",
            props={"class": "text"},
        )

        self.assertEqual(node.props_to_html(), ' class="text"')

    def test_props_to_html_none(self):
        node = HTMLNode(
            tag="p",
            value="Hello",
            props=None,
        )

        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_empty_dict(self):
        node = HTMLNode(
            tag="p",
            value="Hello",
            props={},
        )

        self.assertEqual(node.props_to_html(), "")

    def test_repr(self):
        node = HTMLNode(
            tag="p",
            value="Hello",
            children=None,
            props={"class": "text"},
        )

        self.assertEqual(
            repr(node),
            "HTMLNode(p, Hello, None, {'class': 'text'})"
        )

    def test_attributes_stored_correctly(self):
        children = [HTMLNode("b", "bold text")]
        node = HTMLNode(
            tag="p",
            value="Hello",
            children=children,
            props={"id": "main"},
        )

        self.assertEqual(node.tag, "p")
        self.assertEqual(node.value, "Hello")
        self.assertEqual(node.children, children)
        self.assertEqual(node.props, {"id": "main"})


if __name__ == "__main__":
    unittest.main()
