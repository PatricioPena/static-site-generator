from htmlnode import HTMLNode
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node
from htmlnode import ParentNode, LeafNode

def markdown_to_blocks(markdown):
    markdown_list = markdown.split("\n\n")
    markdown_no_ws = []
    for item in markdown_list:
        item = item.strip()
        if item != "":
            markdown_no_ws.append(item)
    return markdown_no_ws
            
from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDEREDLIST = "unordered_list"
    ORDEREDLIST = "ordered_list"

def block_to_block_type(markdown_block):

    if markdown_block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    
    markdown_block = markdown_block.split("\n")
    if markdown_block[0].startswith("```") and markdown_block[-1] == "```":
        return BlockType.CODE
    
    quote_counter = 0
    unordered_list_counter = 0
    ordered_list_counter = 0
    ordered = 1

    for item in markdown_block:
        if item.startswith(">"):
            quote_counter += 1
        if item.startswith("- "):
            unordered_list_counter += 1
        if item.startswith(f"{ordered}. "):
            ordered += 1
            ordered_list_counter += 1

    if quote_counter == len(markdown_block):
        return BlockType.QUOTE
    if unordered_list_counter == len(markdown_block):
        return BlockType.UNORDEREDLIST
    if ordered_list_counter == len(markdown_block):
        return BlockType.ORDEREDLIST
    return BlockType.PARAGRAPH

#---
def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        html_node = block_to_html_node(block)
        children.append(html_node)
    return ParentNode("div", children)


def block_to_html_node(block):
    block_type = block_to_block_type(block)
    if block_type == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)
    if block_type == BlockType.HEADING:
        return heading_to_html_node(block)
    if block_type == BlockType.CODE:
        return code_to_html_node(block)
    if block_type == BlockType.QUOTE:
        return quote_to_html_node(block)
    if block_type == BlockType.UNORDEREDLIST:
        return ulist_to_html_node(block)
    if block_type == BlockType.ORDEREDLIST:
        return olist_to_html_node(block)
    raise ValueError("invalid block type")

def paragraph_to_html_node(block):
    lines = block.split("\n")
    cleaned = [line.strip() for line in lines]
    text = " ".join(cleaned)
    children = text_to_children(text)
    return ParentNode("p", children)

def heading_to_html_node(block):
    if block.startswith("# "):
        block_tag = "h1"
        block_value = block[2::]
    elif block.startswith("## "):
        block_tag = "h2"
        block_value = block[3::]
    elif block.startswith("### "):
        block_tag = "h3"
        block_value = block[4::]
    elif block.startswith("#### "):
        block_tag = "h4"
        block_value = block[5::]
    elif block.startswith("##### "):
        block_tag = "h5"
        block_value = block[6::]
    elif block.startswith("###### "):
        block_tag = "h6"
        block_value = block[7::]
    else: 
        raise ValueError("invalid heading")
    children = text_to_children(block_value)
    return ParentNode(block_tag, children)
    

def code_to_html_node(block):
    if not block.startswith("```") or not block.endswith("```"):
        raise ValueError("invalid code block")
    text = block[4:-3]
    return ParentNode("pre", [LeafNode("code", text)])

def quote_to_html_node(block):
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        if not line.startswith(">"):
            raise ValueError("invalid quote block")
        new_lines.append(line.lstrip(">").strip())
    content = " ".join(new_lines)
    children = text_to_children(content)
    return ParentNode("blockquote", children)

def ulist_to_html_node(block):
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        if not line.startswith("-"):
            raise ValueError("invalid list block")
        new_line = line.lstrip("-").strip()
        children = text_to_children(new_line)
        li_node = ParentNode("li", children)
        new_lines.append(li_node)
    return ParentNode("ul", new_lines)


def olist_to_html_node(block):
    lines = block.split("\n")
    new_lines = []
    counter = 1
    for line in lines:
        if not line.startswith(f"{counter}. "):
            raise ValueError("invalid list block")
        prefix = f"{counter}. "
        new_line = line[len(prefix):]
        children = text_to_children(new_line)
        li_node = ParentNode("li", children)
        new_lines.append(li_node)
        counter += 1
    return ParentNode("ol", new_lines)
#---
def text_to_children(text):
    list_html_nodes = []
    nodes = text_to_textnodes(text)
    for node in nodes:
        node = text_node_to_html_node(node)
        list_html_nodes.append(node)
    return list_html_nodes