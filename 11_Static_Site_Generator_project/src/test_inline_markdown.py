import unittest
from textnode import TextType, TextNode
from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links

class TestSplitNodesDelimiter(unittest.TestCase):
  def test_delimiter_bold_type(self):
    old_nodes = [TextNode("This is **bold** text", TextType.TEXT)]
    delimiter = "**"
    text_type = TextType.BOLD
    split_nodes = split_nodes_delimiter(old_nodes, delimiter, text_type)
    self.assertEqual(split_nodes, [TextNode("This is ", TextType.TEXT), TextNode("bold", TextType.BOLD), TextNode(" text", TextType.TEXT),])

  def test_delimiter_italic_type(self):
    old_nodes = [TextNode("This is an _italic_ text", TextType.TEXT)]
    delimiter = "_"
    text_type = TextType.ITALIC
    split_nodes = split_nodes_delimiter(old_nodes, delimiter, text_type)
    self.assertEqual(split_nodes, [TextNode("This is an ", TextType.TEXT), TextNode("italic", TextType.ITALIC), TextNode(" text", TextType.TEXT),])

  def test_delimiter_code_type(self):
    old_nodes = [TextNode("This is a `code` text", TextType.TEXT)]
    delimiter = "`"
    text_type = TextType.CODE
    split_nodes = split_nodes_delimiter(old_nodes, delimiter, text_type)
    self.assertEqual(split_nodes, [TextNode("This is a ", TextType.TEXT), TextNode("code", TextType.CODE), TextNode(" text", TextType.TEXT),])

  def test_Invalid_markdown(self):
    old_nodes = [TextNode("This is a **unclosed bold text", TextType.TEXT)]
    delimiter = "**"
    text_type = TextType.BOLD
    with self.assertRaises(ValueError):
      split_nodes_delimiter(old_nodes, delimiter, text_type)

class TextExtractMarkdownImagesAndLinks(unittest.TestCase):
  def test_images(self):
    matches = extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)")
    self.assertEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

  def test_links(self):
    matches = extract_markdown_links("This is text with a link [to boot dev](https://www.boot.dev)")
    self.assertEqual([("to boot dev", "https://www.boot.dev")], matches)

  def test_mixed_text_images(self):
    matches = extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and a link [to boot dev](https://www.boot.dev)")
    self.assertEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

  def test_mixed_text_links(self):
    matches = extract_markdown_links("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and a link [to boot dev](https://www.boot.dev)")
    self.assertEqual([("to boot dev", "https://www.boot.dev")], matches)

  def test_no_matches(self):
    matches_images = extract_markdown_images("This is a simple text.")
    matches_links = extract_markdown_links("This is a simple text.")
    self.assertEqual([], matches_images)
    self.assertEqual([], matches_links)

if __name__ == "__main__":
  unittest.main()