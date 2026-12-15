import unittest
from textnode import TextNode, TextType, text_node_to_html_node

class TestTextNode(unittest.TestCase):
  def test_eq(self):
    node = TextNode("This is a text node", TextType.BOLD)
    node2 = TextNode("This is a text node", TextType.BOLD)
    self.assertEqual(node, node2)

  def test_not_eq_type(self):
    node = TextNode("This is a text node", TextType.LINK)
    node2 = TextNode("This is a text node", TextType.ITALIC)
    self.assertNotEqual(node, node2)

  def test_not_eq_text(self):
    node = TextNode("This is not a text node", TextType.LINK)
    node2 = TextNode("This is a text node", TextType.LINK)
    self.assertNotEqual(node, node2)

  def test_not_eq_url(self):
    node = TextNode("This is a text node", TextType.LINK, "https://www.boot.dev")
    node2 = TextNode("This is a text node", TextType.LINK)
    self.assertNotEqual(node, node2)

class TestTextNodeToHtmlNode(unittest.TestCase):
  def test_plain_text(self):
    node = TextNode("This is a text node", TextType.TEXT)
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, None)
    self.assertEqual(html_node.value, "This is a text node") 

  def test_bold_text(self):
    node = TextNode("This is a text node", TextType.BOLD)
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, "b")
    self.assertEqual(html_node.value, "This is a text node")

  def test_italic_text(self):
    node = TextNode("This is a text node", TextType.ITALIC)
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, "i")
    self.assertEqual(html_node.value, "This is a text node")

  def test_code_text(self):
    node = TextNode("This is a text node", TextType.CODE)
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, "code")
    self.assertEqual(html_node.value, "This is a text node")

  def test_link_text(self):
    node = TextNode("Click", TextType.LINK, "https://www.google.com")
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, "a")
    self.assertEqual(html_node.value, "Click")
    self.assertEqual(html_node.props, {"href": "https://www.google.com"})

  def test_image_text(self):
    node = TextNode("Click", TextType.IMAGE, "https://www.google.com")
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, "img")
    self.assertEqual(html_node.value, "")
    self.assertEqual(html_node.props, {"src": "https://www.google.com", "alt": "Click"})

  def test_invalid_type(self):
    node = TextNode("oops", "not a valid type")
    with self.assertRaises(ValueError):
      html_node = text_node_to_html_node(node)



if __name__ == "__main__":
  unittest.main()
