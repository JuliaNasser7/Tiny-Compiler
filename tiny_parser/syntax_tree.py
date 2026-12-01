"""Syntax tree node.  Owner: Member 2

Shape follows Fig. 3.9: statements are rectangles, expressions are ovals.
Children = sub-nodes (drawn below). Sibling = next statement (drawn to the right).
"""


class Node:
    def __init__(self, label, shape="rect", children=None, sibling=None):
        self.label = label          # e.g. "read (x)", "if", "op (<)", "const (0)"
        self.shape = shape          # "rect" (statement) or "oval" (expression)
        self.children = children or []
        self.sibling = sibling

    def __repr__(self):
        return f"Node({self.label!r})"


def tree_to_text(node, indent=0):
    """Console/file fallback: describe the tree with indentation."""
    lines = []
    while node is not None:
        lines.append("  " * indent + node.label)
        for child in node.children:
            lines.append(tree_to_text(child, indent + 1))
        node = node.sibling
    return "\n".join(lines)
