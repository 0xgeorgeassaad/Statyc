from statyc.split_nodes_image import split_nodes_image
from statyc.split_nodes_link import split_nodes_link
from statyc.split_nodes_delimiter import split_nodes_delimiter
from statyc.textnode import TextNode, TextType

def text_to_textnodes(text):
    src = TextNode(text, TextType.TEXT)
    nodes = split_nodes_delimiter([src], "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes


