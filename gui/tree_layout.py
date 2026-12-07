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

    children_width = sum(
        subtree_width(child) + sibling_chain_width(child.sibling) for child in children
    )
    gaps_width = (len(children) - 1) * H_GAP
    return max(NODE_W, children_width + gaps_width)


def sibling_chain_width(node: Node | None) -> int:
    """Return the width of a node and all following siblings, including gaps."""
    if node is None:
        return 0
    return H_GAP + subtree_width(node) + sibling_chain_width(node.sibling)


def compute_layout(root: Node):
    """Return {node: (x, y)} where (x, y) is the CENTER of each node.

    TODO (Member 1):
      1. Write subtree_width(node): the width needed by `node` and its
         children (NOT its sibling).
            - no children  -> NODE_W
            - children     -> max(NODE_W, sum of children's full widths + gaps)
         A child's "full width" includes the siblings chained after it
         (a statement sequence such as then_part / body).
      2. Write place(node, x_left, depth, positions):
            - put `node` at the center of its own subtree width
            - place each child below it (depth + 1), left to right
            - then move x_left past this subtree and place node.sibling
              at the same depth
      3. Call place(root, MARGIN, 0, positions) and return positions.
      4. Test on the factorial sample and compare with Fig. 3.9.
         Also try a deeply nested program: nothing should overlap.

    Hint: iter_nodes(root) from tiny_parser.syntax_tree walks every node,
    which is handy for checking overlaps in a quick test.
    """
    raise NotImplementedError


def drawing_size(positions):
    """Return (width, height) of the whole drawing, for the canvas scrollregion.

    TODO (Member 1): use the largest x and y in `positions`, plus NODE_W/2,
    NODE_H/2 and MARGIN.
    """
    raise NotImplementedError
