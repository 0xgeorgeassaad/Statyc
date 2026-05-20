from statyc.textnode import TextType, TextNode


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    res = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            res.append(node)
        else:
            sections = node.text.split(delimiter)
            for i, section in enumerate(sections):
                if section == "":
                    continue
                if i % 2 == 0:
                    res.append(TextNode(section, TextType.TEXT))
                else:
                    res.append(TextNode(section, text_type))
    return res
