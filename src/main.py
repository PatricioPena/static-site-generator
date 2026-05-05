from textnode import TextNode
from textnode import TextType
import os
import shutil
from gencontent import generate_page
import sys

def main():
    text_node_test = TextNode("pat is testing", TextType.LINK, "https://www.boot.dev")

    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    
    print(text_node_test)

    destination_dir = "./docs"
    source_dir = "./static"
    if os.path.exists(source_dir):
        if not os.path.exists(destination_dir):
            os.mkdir(destination_dir)
        shutil.rmtree(destination_dir)
        os.mkdir(destination_dir)
        #source_list_dir = os.listdir(source_dir)
        copy_files_recursive(source_dir, destination_dir)
        #generate_page("content/index.md", "template.html", "public/index.html")
        generate_pages_recursive("content", "template.html", destination_dir, basepath)
    else:
        raise ValueError("Paths are not correct")

def copy_files_recursive(source, dest):
        for item in os.listdir(source):
            from_path = os.path.join(source, item)
            to_path = os.path.join(dest, item)
            if os.path.isfile(from_path):
                shutil.copy(from_path, to_path)
            else:
                os.mkdir(to_path)
                copy_files_recursive(from_path, to_path
                )

def generate_pages_recursive(source, template, dest, basepath):
    for item in os.listdir(source):
        from_path = os.path.join(source, item)
        to_path = os.path.join(dest, item)
        if os.path.isdir(from_path):
            os.mkdir(to_path)
            generate_pages_recursive(from_path, template, to_path, basepath)
        elif from_path.endswith(".md"):
            to_path = to_path.replace(".md", ".html")
            generate_page(from_path, template, to_path, basepath)
main()