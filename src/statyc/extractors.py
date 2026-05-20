import re


def extract_markdown_images(text):
    imgs = re.findall(r"!\[([^\]]*)\]\(([^\)]+)\)", text)
    return imgs

def extract_markdown_links(text):
    return re.findall(r"(?<!\!)\[([^\]]*)\]\(([^\)]+)\)", text)
