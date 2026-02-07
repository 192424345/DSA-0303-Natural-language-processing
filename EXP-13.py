class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children or []

    def display(self, level=0):
        print("  " * level + self.label)
        for child in self.children:
            child.display(level + 1)
tree = Tree("S", [
    Tree("NP", [Tree("dog")]),
    Tree("VP", [Tree("runs")])
])
tree.display()
