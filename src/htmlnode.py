
class HTMLNode:
    
    def __init__(self, tag = None, value = None, children = None, props = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):

        raise NotImplementedError("This hasn't been implemented yet")
    
    def props_to_html(self):
        if self.props:
            prop_string = ""
            for prop in self.props:
                prop_string += f' {prop}="{self.props[prop]}"'
            return prop_string
        else:
            return ""
    
    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"
        
class LeafNode(HTMLNode):

    def __init__(self, tag, value, props = None):
        super().__init__(tag, value, children=None, props = props)
    
    def to_html(self):
        #result = super().to_html()
        if self.value is None:
            raise ValueError("Leaf Node has no value, the Leaf must have a value")
        if not self.tag:
            return (f"{self.value}")
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return(f"LeafNode({self.tag}, {self.value}, {self.props})")
    
class ParentNode(HTMLNode):
    def __init__(self, tag, children, props = None):
        super().__init__(tag, value = None, children = children, props = props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Parent Node has no tag, the Parent must have a tag")
        
        if self.children is None:
            raise ValueError("Leaf Node has no value, the Leaf must have a value")
        all_children = ""
        for child in self.children:
            all_children += child.to_html()
        return f"<{self.tag}>{all_children}</{self.tag}>"
        
    