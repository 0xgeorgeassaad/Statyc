from statyc.htmlnode import HTMLNode

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)
    def to_html(self):
        if self.value is None:
            raise ValueError("invalid HTML: no value")
        if self.tag is None:
            return self.value
        res = f"<{self.tag}"
        res += self.props_to_html()
        res += f">{self.value if self.value else ""}</{self.tag}>"
        return res
    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"

