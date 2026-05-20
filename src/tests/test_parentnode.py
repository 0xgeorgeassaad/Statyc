import unittest
from statyc.leafnode import LeafNode
from statyc.parentnode import ParentNode


class TestParentNode(unittest.TestCase):

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span>child</span></div>"
        )

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])

        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    # -------------------------
    # Added comprehensive tests
    # -------------------------

    def test_multiple_children(self):
        node = ParentNode(
            "ul",
            [
                LeafNode("li", "item 1"),
                LeafNode("li", "item 2"),
                LeafNode("li", "item 3"),
            ],
        )

        self.assertEqual(
            node.to_html(),
            "<ul><li>item 1</li><li>item 2</li><li>item 3</li></ul>",
        )

    def test_mixed_leaf_and_parent_children(self):
        node = ParentNode(
            "div",
            [
                LeafNode("span", "text"),
                ParentNode("b", [LeafNode(None, "bold text")]),
            ],
        )

        self.assertEqual(
            node.to_html(),
            "<div><span>text</span><b>bold text</b></div>",
        )

    def test_no_tag_raises_error(self):
        node = ParentNode(
            None,
            [LeafNode("span", "text")],
        )

        with self.assertRaises(ValueError):
            node.to_html()

    def test_no_children_raises_error_none(self):
        node = ParentNode("div", None)

        with self.assertRaises(ValueError):
            node.to_html()

    def test_no_children_raises_error_empty_list(self):
        node = ParentNode("div", [])

        with self.assertRaises(ValueError):
            node.to_html()

    def test_nested_deep_tree(self):
        node = ParentNode(
            "html",
            [
                ParentNode(
                    "body",
                    [
                        ParentNode(
                            "div",
                            [
                                LeafNode("p", "deep text"),
                            ],
                        )
                    ],
                )
            ],
        )

        self.assertEqual(
            node.to_html(),
            "<html><body><div><p>deep text</p></div></body></html>",
        )


if __name__ == "__main__":
    unittest.main()
