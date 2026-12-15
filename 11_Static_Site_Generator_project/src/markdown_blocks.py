from enum import Enum

class BlockType(Enum):
  PARAGRAPH = "paragraph"
  HEADING = "heading"
  CODE = "code"
  QUOTE = "quote"
  UNORDERED_LIST = "unordered_list"
  ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown):
  clean_block = []
  splitted_block =  markdown.split("\n\n")
  for block in splitted_block:
    stripped_block = block.strip()
    if stripped_block != "":
     clean_block.append(stripped_block)
  return clean_block

def block_to_block_type(block):
  lines = block.split("\n")
  counter = 1

  if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
    return BlockType.HEADING

  if block.startswith("```\n") and block.endswith("```"):
    return BlockType.CODE

  is_quote = True
  for line in lines:
    if not line.startswith(">"):
        is_quote = False
        break
  if is_quote:
    return BlockType.QUOTE

  is_unordered_list = True
  for line in lines:
    if not line.startswith("- "):
        is_unordered_list = False
        break
  if is_unordered_list:
    return BlockType.UNORDERED_LIST

  is_ordered_list = True
  for line in lines:
    if not line.startswith(f"{counter}. "):
      is_ordered_list = False
    counter += 1
  if is_ordered_list:
    return BlockType.ORDERED_LIST

  
  return BlockType.PARAGRAPH
