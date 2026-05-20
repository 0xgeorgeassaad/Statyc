from statyc.textnode import TextNode, TextType
import re
def split_nodes_link(old_nodes):
    new_nodes = []

    for node in old_nodes:
        # Only process plain text nodes
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        matches = re.finditer(
            r"(?<!\!)\[([^\]]*)\]\(([^\)]+)\)", text
        )

        last_index = 0

        for match in matches:
            start, end = match.span()
            link_text = match.group(1)
            link_url = match.group(2)

            # Text before the link
            if start > last_index:
                new_nodes.append(
                    TextNode(
                        text[last_index:start],
                        TextType.TEXT,
                    )
                )

            # The link itself
            new_nodes.append(
                TextNode(
                    link_text,
                    TextType.LINK,
                    link_url,
                )
            )

            last_index = end

        # Remaining text after last link
        if last_index < len(text):
            new_nodes.append(
                TextNode(
                    text[last_index:],
                    TextType.TEXT,
                )
            )

    return new_nodes
