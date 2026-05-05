import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test1_repr(self):
        child = HTMLNode("p", "child", None, None)
        node = HTMLNode("p", "hello", [child], {"href": "https://www.google.com"})
        self.assertEqual(
            node.__repr__(),
            "HTMLNode(p, hello, children: [HTMLNode(p, child, children: None, None)], {'href': 'https://www.google.com'})"
        )

    def test2_repr(self):
        node = HTMLNode("p", "hello", None, {"href": "https://www.google.com"})
        self.assertEqual(
            node.__repr__(),
            "HTMLNode(p, hello, children: None, {'href': 'https://www.google.com'})"
        )

    def test1_props(self):
        node = HTMLNode("p", "hello", None, {})
        self.assertEqual(node.props_to_html(),"")

    def test2_props(self):
        node = HTMLNode("p", "hello", None, {"href": "https://www.google.com"})
        self.assertEqual(node.props_to_html(),' href="https://www.google.com"')

    def test3_props(self):
        node = HTMLNode("p", "hello", None, {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(),' href="https://www.google.com" target="_blank"')

    ##tests for child
    def test1_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()
    
    def test_leaf_no_tag(self):
        node = LeafNode(None, "Hello, world")
        self.assertEqual(node.to_html(), "Hello, world")

    ##tests for parent
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

def test_to_html_with_grandchildren(self):
    grandchild_node = LeafNode("b", "grandchild")
    child_node = ParentNode("span", [grandchild_node])
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(
        parent_node.to_html(),
        "<div><span><b>grandchild</b></span></div>",
    )

if __name__ == "__main__":
    unittest.main()