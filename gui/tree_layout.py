"""Computes x/y positions for every node of the syntax tree.

OWNER: Member 1        USED BY: gui/tree_view.py (Member 2)

Rules (see Fig. 3.9 in the project spec):
  - children are placed BELOW their parent, centered under it
  - the sibling (next statement) is placed to the RIGHT of the whole subtree
    of the current statement, at the same y
  - no two nodes may overlap

Node fields (tiny_parser/syntax_tree.py):
  node.label, node.shape ("rect" / "oval"), node.children (list), node.sibling
"""

from tiny_parser.syntax_tree import Node

# Spacing constants (pixels). Tune them when you see the drawing.
NODE_W = 90  # width of one node box
NODE_H = 36  # height of one node box
H_GAP = 24  # horizontal gap between neighbouring subtrees
V_GAP = 50  # vertical gap between a parent and its children
MARGIN = 30  # space around the whole drawing


def subtree_width(node: Node) -> int:
    """Return the width of this node and its descendants, excluding its sibling."""
    children = node.children or []
    if not children:
        return NODE_W

    children_width = sum(sibling_chain_width(child) for child in children)
    children_width += (len(children) - 1) * H_GAP
    return max(NODE_W, children_width)


def sibling_chain_width(node: Node | None) -> int:
    """Return the width of a node and following siblings, including gaps."""
    if node is None:
        return 0
    own_width = subtree_width(node)
    if node.sibling is None:
        return own_width
    return own_width + H_GAP + sibling_chain_width(node.sibling)


def place(node: Node, x_left, depth, positions):
    """Add positions for this node, its descendants, and its sibling chain."""
    current_width = subtree_width(node)
    positions[node] = (
        x_left + current_width / 2.0,
        MARGIN + depth * (NODE_H + V_GAP),
    )

    children_width = sum(sibling_chain_width(child) for child in node.children)
    if node.children:
        children_width += (len(node.children) - 1) * H_GAP
    children_x = x_left + (current_width - children_width) / 2.0

    for index, child in enumerate(node.children):
        place(child, children_x, depth + 1, positions)
        children_x += sibling_chain_width(child)
        if index < len(node.children) - 1:
            children_x += H_GAP

    if node.sibling is not None:
        place(node.sibling, x_left + current_width + H_GAP, depth, positions)


def compute_layout(root: Node):
    """Return {node: (x, y)} where (x, y) is the CENTER of each node.

    Hint: iter_nodes(root) from tiny_parser.syntax_tree walks every node,
    which is handy for checking overlaps in a quick test.
    """
    if root is None:
        raise ValueError("root must be a syntax tree node, not None")

    positions = {}
    place(root, MARGIN, 0, positions)
    return positions


def drawing_size(positions):
    """Return (width, height) of the whole drawing, for the canvas scrollregion.

    The positions are node centers. Add half a node's dimensions and the outer
    margin so the entire drawing remains visible within the scroll region.
    """
    if not positions:
        return 2 * MARGIN, 2 * MARGIN

    max_x = max(x for x, _ in positions.values())
    max_y = max(y for _, y in positions.values())
    return max_x + NODE_W / 2 + MARGIN, max_y + NODE_H / 2 + MARGIN
