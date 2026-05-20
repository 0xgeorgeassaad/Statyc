import unittest

from statyc.extractors import (
    extract_markdown_images,
    extract_markdown_links,
)


class TestMarkdownExtraction(unittest.TestCase):

    # -------------------------
    # IMAGE TESTS
    # -------------------------

    def test_extract_markdown_images_single(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )

        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches
        )

    def test_extract_markdown_images_multiple(self):
        matches = extract_markdown_images(
            "Text with ![first](https://a.com/1.png) and "
            "![second](https://a.com/2.png)"
        )

        self.assertListEqual(
            [
                ("first", "https://a.com/1.png"),
                ("second", "https://a.com/2.png"),
            ],
            matches
        )

    def test_extract_markdown_images_none(self):
        matches = extract_markdown_images(
            "This text has no markdown images"
        )

        self.assertListEqual([], matches)

    def test_extract_markdown_images_empty_alt(self):
        matches = extract_markdown_images(
            "An image with empty alt text ![](https://a.com/img.png)"
        )

        self.assertListEqual(
            [("", "https://a.com/img.png")],
            matches
        )

    def test_extract_markdown_images_complex_url(self):
        matches = extract_markdown_images(
            "![img](https://example.com/image-file_123.png?size=large)"
        )

        self.assertListEqual(
            [
                (
                    "img",
                    "https://example.com/image-file_123.png?size=large"
                )
            ],
            matches
        )

    def test_extract_markdown_images_ignores_links(self):
        matches = extract_markdown_images(
            "A regular [link](https://boot.dev)"
        )

        self.assertListEqual([], matches)

    # -------------------------
    # LINK TESTS
    # -------------------------

    def test_extract_markdown_links_single(self):
        matches = extract_markdown_links(
            "This is a [link](https://www.boot.dev)"
        )

        self.assertListEqual(
            [("link", "https://www.boot.dev")],
            matches
        )

    def test_extract_markdown_links_multiple(self):
        matches = extract_markdown_links(
            "Visit [Google](https://google.com) and "
            "[YouTube](https://youtube.com)"
        )

        self.assertListEqual(
            [
                ("Google", "https://google.com"),
                ("YouTube", "https://youtube.com"),
            ],
            matches
        )

    def test_extract_markdown_links_none(self):
        matches = extract_markdown_links(
            "There are no links here"
        )

        self.assertListEqual([], matches)

    def test_extract_markdown_links_empty_anchor(self):
        matches = extract_markdown_links(
            "[](https://empty.com)"
        )

        self.assertListEqual(
            [("", "https://empty.com")],
            matches
        )

    def test_extract_markdown_links_complex_url(self):
        matches = extract_markdown_links(
            "[search](https://google.com/search?q=python)"
        )

        self.assertListEqual(
            [
                (
                    "search",
                    "https://google.com/search?q=python"
                )
            ],
            matches
        )

    def test_extract_markdown_links_ignores_images(self):
        matches = extract_markdown_links(
            "![image](https://example.com/image.png)"
        )

        self.assertListEqual([], matches)

    # -------------------------
    # MIXED CONTENT TESTS
    # -------------------------

    def test_extract_both_images_and_links(self):
        text = (
            "Here is an ![image](https://img.com/a.png) "
            "and a [link](https://boot.dev)"
        )

        image_matches = extract_markdown_images(text)
        link_matches = extract_markdown_links(text)

        self.assertListEqual(
            [("image", "https://img.com/a.png")],
            image_matches
        )

        self.assertListEqual(
            [("link", "https://boot.dev")],
            link_matches
        )


if __name__ == "__main__":
    unittest.main()
