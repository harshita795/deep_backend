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

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
  new_nodes = []
  for old_node in old_nodes:
    if old_node.text_type != TextType.TEXT:
      new_nodes.append(old_node)
      continue
    original_text = old_node.text
    images = extract_markdown_images(original_text)
    if len(images) == 0:
      new_nodes.append(old_node)
      continue
    for image_alt, image_link in images:
      sections = original_text.split(f"![{image_alt}]({image_link})", 1)
      if len(sections) != 2:
        raise ValueError("Invalid markdown, image section not closed")
      if sections[0] != "":
        new_nodes.append(TextNode(sections[0], TextType.TEXT))
      new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
      original_text = sections[1]
    if original_text != "":
      new_nodes.append(TextNode(original_text, TextType.TEXT))
  return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
  new_nodes = []
  for old_node in old_nodes:
    if old_node.text_type != TextType.TEXT:
      new_nodes.append(old_node)
      continue
    original_text = old_node.text
    links = extract_markdown_links(original_text)
    if len(links) == 0:
      new_nodes.append(old_node)
      continue
    for link_text, link_url in links:
      sections = original_text.split(f"[{link_text}]({link_url})", 1)
      if len(sections) != 2:
        raise ValueError("Invalid markdown, link section not closed")
      if sections[0] != "":
        new_nodes.append(TextNode(sections[0], TextType.TEXT))
      new_nodes.append(TextNode(link_text, TextType.LINK, link_url))
      original_text = sections[1]
    if original_text != "":
      new_nodes.append(TextNode(original_text, TextType.TEXT))
  return new_nodes

def text_to_textnodes(text):
  nodes = [TextNode(text, TextType.TEXT)]
  nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
  nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
  nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
  nodes = split_nodes_image(nodes)
  nodes = split_nodes_link(nodes)
  return nodes