import re
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
  splitted_nodes = []
  for old_node in old_nodes:
    if old_node.text_type != TextType.TEXT:
      splitted_nodes.append(old_node)
      continue
    sections = old_node.text.split(delimiter)
    if len(sections) % 2 == 0:
      raise ValueError("Invalid Markdown, formatted section not closed")
    split_nodes = []
    for i in range(len(sections)):
      if sections[i] == "":
        continue
      if i % 2 == 0:
        split_nodes.append(TextNode(sections[i], TextType.TEXT))
      else:
        split_nodes.append(TextNode(sections[i], text_type))
    splitted_nodes.extend(split_nodes)
  return splitted_nodes

def extract_markdown_images(text):
  extracted_images = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
  return extracted_images
  
def extract_markdown_links(text):
  extracted_links = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
  return extracted_links