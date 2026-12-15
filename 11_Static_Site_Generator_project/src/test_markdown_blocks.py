import unittest
from markdown_blocks import markdown_to_blocks, BlockType, block_to_block_type

class TestMarkdownToBlocks(unittest.TestCase):
  def test_markdown_to_blocks(self):
    md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
    blocks = markdown_to_blocks(md)
    self.assertEqual(blocks, [
      "This is **bolded** paragraph",
      "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
      "- This is a list\n- with items",
      ],
    )

  def test_markdown_to_blocks_excessive_newlines(self):
    md = """


This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line





- This is a list
- with items


"""
    blocks = markdown_to_blocks(md)
    self.assertEqual(blocks, [
      "This is **bolded** paragraph",
      "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
      "- This is a list\n- with items",
      ],
    )

  def test_markdown_to_blocks_whitespaces(self):
    md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line


- This is a list
- with items
"""
    blocks = markdown_to_blocks(md)
    self.assertEqual(blocks, [
      "This is **bolded** paragraph",
      "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
      "- This is a list\n- with items",
      ],
    )

  def test_markdown_to_blocks_blank_input(self):
    md = ""
    blocks = markdown_to_blocks(md)
    self.assertEqual(blocks, [])


class TestBlockToBlockType(unittest.TestCase):
  def test_valid_headings(self):
    block = "# This is a heading"
    block_type = block_to_block_type(block)
    self.assertEqual(block_type, BlockType.HEADING)

  def test_invalid_headings(self):
    block = "####### This is a heading"
    block_type = block_to_block_type(block)
    self.assertEqual(block_type, BlockType.PARAGRAPH)

  def test_code_block(self):
    block = """```
This is code block
```"""
    block_type = block_to_block_type(block)
    self.assertEqual(block_type, BlockType.CODE)

  def test_quote_block(self):
    block = "> This is quote block"
    block_type = block_to_block_type(block)
    self.assertEqual(block_type, BlockType.QUOTE)

  def test_unordered_list_block(self):
    block = """- This is starting unordered list
- This is unordered list"""
    block_type = block_to_block_type(block)
    self.assertEqual(block_type, BlockType.UNORDERED_LIST)

  def test_ordered_list_block(self):
    block = """1. This is starting unordered list
2. This is unordered list"""
    block_type = block_to_block_type(block)
    self.assertEqual(block_type, BlockType.ORDERED_LIST)

if __name__ == "__main__":
  unittest.main()