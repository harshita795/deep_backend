import unittest
from htmlnode import HTMLNode, LeafNode

class TestHTMLNode(unittest.TestCase):
  def test_html_to_props_with_None(self):
    node = HTMLNode(props=None)
    self.assertEqual(node.props_to_html(), "")

  def test_html_to_props_with_empty(self):
    node = HTMLNode(props={})
    self.assertEqual(node.props_to_html(), "")

  def test_html_to_props_with_key(self):
    node = HTMLNode(props={"href": "https://google.com"})
    self.assertEqual(node.props_to_html(), ' href="https://google.com"')

  def test_html_to_props_multiple(self):
    node = HTMLNode(props={"href": "https://google.com", "target": "_blank"})
    self.assertEqual(node.props_to_html(), ' href="https://google.com" target="_blank"')

class TestLeafNode(unittest.TestCase):
  def test_standard_tag(self):
    node = LeafNode(tag="p", value="Harshita", props=None)
    self.assertEqual(node.to_html(), "<p>Harshita</p>")

  def test_tag_with_attributes(self):
    node = LeafNode(tag="a", value="click me!", props={"href": "https://google.com"})
    self.assertEqual(node.to_html(), '<a href="https://google.com">click me!</a>')

  def test_raw_text(self):
    node = LeafNode(tag=None, value="raw text")
    self.assertEqual(node.to_html(), "raw text")

  def test_missing_value(self):
    node = LeafNode(tag="p", value=None)
    with self.assertRaises(ValueError):
      node.to_html()


if __name__ == "__main__":
  unittest.main()