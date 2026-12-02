"""Syntax tree node and helpers.

Shape follows Fig. 3.9 of the project spec:
  - statements are rectangles ("rect"), expressions are ovals ("oval")
  - children are drawn BELOW their parent
  - siblings (the next statement in a sequence) are drawn to the RIGHT
"""


class Node:
    def __init__(self, label, shape="rect", children=None, sibling=None):
        self.label = label                # "read (x)", "if", "op (<)", "const (0)", ...
        self.shape = shape                # "rect" (statement) or "oval" (expression)
        self.children = children or []    # sub-nodes, drawn below
        self.sibling = sibling            # next statement, drawn to the right

    def __repr__(self):
        return f"Node({self.label!r})"


def iter_nodes(root):
    """Yield every node in the tree (parent, then its children, then its siblings)."""
    node = root
    while node is not None:
        yield node
        for child in node.children:
            yield from iter_nodes(child)
        node = node.sibling


def tree_to_text(node, indent=0):
    """Describe the tree with indentation (console / file fallback).

    Siblings appear at the same indentation, children one level deeper.
    """
    lines = []
    while node is not None:
        lines.append("  " * indent + node.label)
        for child in node.children:
            lines.append(tree_to_text(child, indent + 1))
        node = node.sibling
    return "\n".join(lines)


def save_tree_text(root, path):
    """Write tree_to_text(root) to a file."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(tree_to_text(root) + "\n")
