import unittest
from statyc.split_nodes_link import split_nodes_link
from statyc.textnode import TextNode, TextType


class TestSplitNodeLink(unittest.TestCase):
    def test_split_links_single(self):
        node = TextNode(
            "Go to [Google](https://google.com) now",
            TextType.TEXT,
        )

        new_nodes = split_nodes_link([node])

        self.assertListEqual(
            [
                TextNode("Go to ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "https://google.com"),
                TextNode(" now", TextType.TEXT),
            ],
            new_nodes,
        )


    def test_split_links_multiple(self):
        node = TextNode(
            "Links [one](https://one.com) and [two](https://two.com)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_link([node])

        self.assertListEqual(
            [
                TextNode("Links ", TextType.TEXT),
                TextNode("one", TextType.LINK, "https://one.com"),
                TextNode(" and ", TextType.TEXT),
                TextNode("two", TextType.LINK, "https://two.com"),
            ],
            new_nodes,
        )


    def test_split_links_at_beginning(self):
        node = TextNode(
            "[start](https://start.com) end text",
            TextType.TEXT,
        )

        new_nodes = split_nodes_link([node])

        self.assertListEqual(
            [
                TextNode("start", TextType.LINK, "https://start.com"),
                TextNode(" end text", TextType.TEXT),
            ],
            new_nodes,
        )


    def test_split_links_at_end(self):
        node = TextNode(
            "Beginning [finish](https://finish.com)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_link([node])

        self.assertListEqual(
            [
                TextNode("Beginning ", TextType.TEXT),
                TextNode("finish", TextType.LINK, "https://finish.com"),
            ],
            new_nodes,
        )


    def test_split_links_only_link(self):
        node = TextNode(
            "[only](https://only.com)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_link([node])

        self.assertListEqual(
            [
                TextNode("only", TextType.LINK, "https://only.com"),
            ],
            new_nodes,
        )


    def test_split_links_no_links(self):
        node = TextNode(
            "No links here",
            TextType.TEXT,
        )

        new_nodes = split_nodes_link([node])

        self.assertListEqual(
            [
                TextNode("No links here", TextType.TEXT),
            ],
            new_nodes,
        )

if __name__ == "__main__":
    unittest.main()
