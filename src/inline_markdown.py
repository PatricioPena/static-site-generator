from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    results = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            results.append(node)
            continue
        else:
            pieces = node.text.split(delimiter)
            if len(pieces) % 2 == 0:
                raise Exception("Delimiter was not found in the text")
            else:
                for i, piece in enumerate(pieces):
                    if i % 2 == 0:
                        text_node = TextNode(piece, TextType.TEXT)
                        results.append(text_node)
                    else:
                        type_node = TextNode(piece, text_type)
                        results.append(type_node)
    return results

def extract_markdown_images(text):
    markdown_image = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return markdown_image

def extract_markdown_links(text):
    markdown_link = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return markdown_link

def split_nodes_image(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue     
        remaining_text = old_node.text
        images = extract_markdown_images(old_node.text)    
        for alt, url in images:
            image_node = TextNode(alt, TextType.IMAGE, url)
            sections = remaining_text.split(f"![{alt}]({url})", 1)
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(image_node)
            remaining_text = sections[1]
        if remaining_text != "":
            new_nodes.append(TextNode(remaining_text, TextType.TEXT)) 
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue     
        remaining_text = old_node.text
        links = extract_markdown_links(old_node.text)    
        for alt, url in links:
            link_node = TextNode(alt, TextType.LINK, url)
            sections = remaining_text.split(f"[{alt}]({url})", 1)
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(link_node)
            remaining_text = sections[1]
        if remaining_text != "":
            new_nodes.append(TextNode(remaining_text, TextType.TEXT)) 
    return new_nodes    

def text_to_textnodes(text):
    node = TextNode(text, TextType.TEXT)
    new_bold_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
    new_italic_nodes = split_nodes_delimiter(new_bold_nodes, "_", TextType.ITALIC)
    new_code_nodes = split_nodes_delimiter(new_italic_nodes, "`", TextType.CODE)
    new_image_nodes = split_nodes_image(new_code_nodes)
    new_link_nodes = split_nodes_link(new_image_nodes)
    result = new_link_nodes
    return result
