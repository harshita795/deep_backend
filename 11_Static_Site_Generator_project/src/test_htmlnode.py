import unittest
from htmlnode import HTMLNode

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

if __name__ == "__main__":
  unittest.main()