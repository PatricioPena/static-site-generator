import unittest

from markdown_blocks import markdown_to_blocks, block_to_block_type, BlockType, markdown_to_html_node

class TestSplitNodesDelimiter(unittest.TestCase):
    def test1_markdown_to_blocks(self):
        markdown = "Hello Lucy\n\nThis is Patricio\n\nHow are you?"
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, ["Hello Lucy", "This is Patricio", "How are you?"])

    def test2_markdown_to_blocks(self):
        markdown = "Hello Ozzy\n\nThis is Patricio\n\nHow are you?"
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, ["Hello Ozzy", "This is Patricio", "How are you?"])

    def test3_markdown_to_blocks(self):
        markdown = "Hello Ozzy\n\nThis is Patricio\n\How are you?"
        result = markdown_to_blocks(markdown)
        self.assertEqual(result, ["Hello Ozzy", "This is Patricio\n\How are you?"])

#------------------------------------------------------------------------

    def test_block_to_block_type(self):
        markdown = "# Hello World"
        result = block_to_block_type(markdown)
        self.assertEqual(result, BlockType.HEADING)

    def test1_block_to_block_type(self):
        markdown = "```Python\nHello\n```"
        result = block_to_block_type(markdown)
        self.assertEqual(result, BlockType.CODE)

    def test2_block_to_block_type(self):
        markdown = ">Hello World\n>Lucy"
        result = block_to_block_type(markdown)
        self.assertEqual(result, BlockType.QUOTE)

    def test3_block_to_block_type(self):
        markdown = "- Hello World\n- Lucy"
        result = block_to_block_type(markdown)
        self.assertEqual(result, BlockType.UNORDEREDLIST)

    def test4_block_to_block_type(self):
        markdown = "1. Hello World\n2. Lucy"
        result = block_to_block_type(markdown)
        self.assertEqual(result, BlockType.ORDEREDLIST)

    def test5_block_to_block_type(self):
        markdown = "2. Hello World"
        result = block_to_block_type(markdown)
        self.assertEqual(result, BlockType.PARAGRAPH)

#------------------------------------------------------------------------
    def test_paragraphs(self):
        md = """This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """```
This is text that _should_ remain
the **same** even with inline stuff
```"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

if __name__ == "__main__":
    unittest.main()