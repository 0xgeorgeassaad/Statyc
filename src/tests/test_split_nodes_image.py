import unittest
from statyc.split_nodes_image import split_nodes_image
from statyc.textnode import TextNode, TextType


class TestSplitNodeImage(unittest.TestCase):

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )
    
    def test_split_images_single(self):
        node = TextNode(
            "Before ![alt](https://img.com/1.png) after",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("Before ", TextType.TEXT),
                TextNode("alt", TextType.IMAGE, "https://img.com/1.png"),
                TextNode(" after", TextType.TEXT),
            ],
            new_nodes,
        )


    def test_split_images_multiple(self):
        node = TextNode(
            "One ![first](https://img.com/1.png) two ![second](https://img.com/2.png)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("One ", TextType.TEXT),
                TextNode("first", TextType.IMAGE, "https://img.com/1.png"),
                TextNode(" two ", TextType.TEXT),
                TextNode("second", TextType.IMAGE, "https://img.com/2.png"),
            ],
            new_nodes,
        )


    def test_split_images_at_beginning(self):
        node = TextNode(
            "![start](https://img.com/start.png) then text",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("start", TextType.IMAGE, "https://img.com/start.png"),
                TextNode(" then text", TextType.TEXT),
            ],
            new_nodes,
        )


    def test_split_images_at_end(self):
        node = TextNode(
            "Text before ![end](https://img.com/end.png)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("Text before ", TextType.TEXT),
                TextNode("end", TextType.IMAGE, "https://img.com/end.png"),
            ],
            new_nodes,
        )


    def test_split_images_only_image(self):
        node = TextNode(
            "![only](https://img.com/only.png)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("only", TextType.IMAGE, "https://img.com/only.png"),
            ],
            new_nodes,
        )


    def test_split_images_no_images(self):
        node = TextNode(
            "Just plain text",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("Just plain text", TextType.TEXT),
            ],
            new_nodes,
        )

if __name__ == "__main__":
    unittest.main()
