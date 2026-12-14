class HTMLNode:
  def __init__(self, tag=None, value=None, children=None, props=None):
    self.tag = tag
    self.value = value
    self.children = children
    self.props = props

  def to_html(self):
    raise NotImplementedError

  def props_to_html(self):
    if self.props is None:
      return ""
    props_html = ""
    for key, value in self.props.items():
      props_html += f' {key}="{value}"'
    return props_html
  
  def __repr__(self):
    return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
  
  
class LeafNode(HTMLNode):
  def __init__(self, tag, value, props=None):
    super().__init__(tag, value, None, props)

  def to_html(self):
    if self.value is None:
      raise ValueError
    if self.tag is None:
      return f"{self.value}"
    else:
      return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

  def __repr__(self):
    return f"LeafNode({self.tag}, {self.value}, {self.props})"

class ParentNode(HTMLNode):
  def __init__(self, tag, children, props=None):
    super().__init__(tag, None, children, props)

  def to_html(self):
    if self.tag is None:
      raise ValueError("Tag is missing.")
    if not self.children:
      raise ValueError("Children is missing.")
    else:
      children_html = ""
      for child in self.children:
        children_html += child.to_html()
      return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"

  def __repr__(self):
    return f"ParentNode({self.tag}, {self.children}, {self.props})"







