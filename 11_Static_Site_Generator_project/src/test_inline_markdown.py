import unittest
from textnode import TextType, TextNode
from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link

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

class TextSplitNodesImagesAndLinks(unittest.TestCase):
  def test_split_images(self):
    node = TextNode(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
        TextType.TEXT,
    )
    new_nodes = split_nodes_image([node])
    self.assertListEqual(
        [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.TEXT),
            TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
        ],
        new_nodes,
    )

  def test_split_links(self):
    node = TextNode(
        "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://youtube.com) in the middle",
        TextType.TEXT,
    )
    new_nodes = split_nodes_link([node])
    self.assertListEqual(
        [
            TextNode("This is text with a link ", TextType.TEXT),
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            TextNode(" and ", TextType.TEXT),
            TextNode("to youtube", TextType.LINK, "https://youtube.com"),
            TextNode(" in the middle", TextType.TEXT),
        ],
        new_nodes,
    )

  def test_split_image_single_and_no_links(self):
    image_node = TextNode("![solo](https://example.com)", TextType.TEXT)
    self.assertListEqual(
        [TextNode("solo", TextType.IMAGE, "https://example.com")],
        split_nodes_image([image_node]),
    )

    plain_node = TextNode("Just plain text without links", TextType.TEXT)
    self.assertListEqual([plain_node], split_nodes_link([plain_node]))


if __name__ == "__main__":
  unittest.main()