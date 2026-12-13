# Syntax Tree Layout

This document explains the current implementation in `gui/tree_layout.py` and
the width-focused tests in `tests/test_tree_layout.py`. The layout module
calculates where each syntax-tree node should appear on the GUI canvas and how
large the canvas scroll region should be.

## How nodes represent a tree

Each syntax tree `Node` has:

- `children`: a list of direct subnodes, drawn below the node.
- `sibling`: the next node in the same statement sequence, drawn to the right.

For example, a branch with two statements may be represented like this:

```python
first = Node("read (x)")
first.sibling = Node("write (x)")
branch = Node("if", children=[first])
```

`branch.children` contains the first statement only. The next statement is
reached through `first.sibling`. In contrast, an expression node such as an
operator can have two entries in its `children` list, one for each operand.
Those child branches are drawn side by side below the operator.

## Layout constants

All dimensions are in pixels:

| Constant | Value | Purpose |
| --- | ---: | --- |
| `NODE_W` | 120 | Width reserved for each node shape |
| `NODE_H` | 36 | Height reserved for each node shape |
| `H_GAP` | 24 | Horizontal space between neighboring branches or siblings |
| `V_GAP` | 50 | Extra vertical space between a node and the next tree level |
| `MARGIN` | 30 | Outer margin around the drawing |

The vertical distance between the centers of consecutive levels is
`NODE_H + V_GAP`, or 86 pixels with these settings.

## Width calculations

### `subtree_width(node)`

This function returns the width needed by a node and its descendants. It does
not include the node's own `sibling`; that sibling is placed separately at the
same depth.

- A leaf needs `NODE_W` pixels.
- A node with children needs the larger of `NODE_W` and the total width of its
  child branches.
- Separate entries in `node.children` have `H_GAP` between them.
- Each child branch uses `sibling_chain_width`, so a child and statements
  linked after it are measured together.

For two leaf children, the width is:

```text
max(NODE_W, NODE_W + H_GAP + NODE_W)
= max(90, 90 + 24 + 90)
= 204 pixels
```

For a leaf with a following sibling, the sequence width is `90 + 24 + 90 =
204` pixels. The first leaf's subtree width by itself remains 90 pixels.

### `sibling_chain_width(node)`

This function returns the width of a node and all nodes linked after it through
`.sibling`. It adds one `H_GAP` between adjacent siblings, but not before the
first node. For two leaf siblings, the result is `2 * NODE_W + H_GAP`, or 204
pixels. Passing `None` returns zero.

The distinction is useful: `subtree_width(node)` describes one node's own
subtree, while `sibling_chain_width(node)` describes a whole horizontal
sequence beginning at that node.

## Positioning nodes

### `place(node, x_left, depth, positions)`

`place` recursively fills a shared dictionary:

```python
positions[node] = (center_x, center_y)
```

The arguments mean:

- `node`: the node to position.
- `x_left`: the left edge of the horizontal space reserved for this node's
  subtree.
- `depth`: the node's level, starting at zero for the root.
- `positions`: the dictionary receiving the node-to-center-coordinate entries.

The node's horizontal center is `x_left + subtree_width(node) / 2`. Its
vertical center is `MARGIN + depth * (NODE_H + V_GAP)`. The children are laid
out below it, centered as a group within the subtree width. Each child starts
after the previous child's full sibling-chain width and the required gap.
Finally, if the node has a sibling, that sibling is placed at the same depth,
to the right of this node's entire subtree plus `H_GAP`.

### `compute_layout(root)`

This is the public entry point. It rejects `None` with `ValueError`, creates
the positions dictionary, calls `place(root, MARGIN, 0, positions)`, and
returns the completed mapping. Callers can then use the mapping to draw every
node at its center coordinate.

## Canvas dimensions

`drawing_size(positions)` returns `(width, height)` for the canvas scroll
region. Because each position is a node center, it adds half a node's width or
height and the outer margin to the largest center coordinate. For an empty
positions dictionary, it returns `(2 * MARGIN, 2 * MARGIN)`.

The canvas uses a rectangular scroll region, so the maximum x and y coordinates
determine its right and bottom edges. The layout starts at the top-left margin;
therefore no negative coordinates are expected for a normal tree.

## Tests

Run the focused tests from the project root with:

```powershell
python -m pytest tests/test_tree_layout.py
```

The tests in `tests/test_tree_layout.py` currently cover the width helpers:

1. A leaf has width `NODE_W`.
2. Two direct leaf children need both node widths and one gap.
3. A child's following statement is included in its parent's width, while the
   parent's own sibling is excluded.
4. A nested child's descendants and following sibling are included in the
   ancestor's width.
5. A `None` sibling chain has width zero.
6. Two leaf siblings include the two node widths and exactly one gap between
   them.

These tests check width calculations. They do not currently test the
coordinates from `compute_layout` or the result from `drawing_size`.
