def markdown_to_blocks(markdown):
  clean_block = []
  splitted_block =  markdown.split("\n\n")
  for block in splitted_block:
    stripped_block = block.strip()
    if stripped_block != "":
     clean_block.append(stripped_block)
  return clean_block
    


  

