# Tree Layout Widths

This document describes the width calculations currently implemented in
`gui/tree_layout.py` and the focused tests in `tests/test_tree_layout.py`.

## Tree representation

Each `Node` stores its direct children in `children` and the next statement in
the same sequence in `sibling`. For example, a branch containing two
statements can be represented as:

```python
first = Node("read (x)")
first.sibling = Node("write (x)")
branch = Node("if", children=[first])
```

Here, `branch.children` contains only the first statement. The second statement
is reached through `first.sibling`.

## Width functions

`subtree_width(node)` returns the width needed for `node` and its descendants.
It does not count `node.sibling`, so the next statement at the same level can
be positioned separately. A leaf needs `NODE_W` pixels. A node with children
needs the larger of its own width and the combined widths of its children,
including `H_GAP` spaces between entries in the `children` list.

When measuring a child, the calculation also adds the widths of statements
linked through that child's `sibling` chain. This lets a branch reserve enough
space for its full statement sequence.

`sibling_chain_width(node)` recursively measures a node and the nodes after it
in the sibling chain. In the current implementation, it adds `H_GAP` before
each node in that chain, then adds that node's `subtree_width`. Therefore, for
two leaf siblings, its result is `2 * NODE_W + 2 * H_GAP`. A `None` chain has
width zero.

## Tests

Run the tests from the project root with:

```powershell
python -m pytest tests/test_tree_layout.py
```

The tests in `tests/test_tree_layout.py` check:

1. A leaf has width `NODE_W`.
2. A parent with two leaf children uses the larger of its own width and the
   children's combined width plus one gap.
3. A child statement's sibling is included in its parent's width, while the
   parent's own sibling is excluded.
4. A nested child's descendants and following sibling are included in the
   ancestor's width.
5. A `None` sibling chain has width zero.
6. A two-node leaf sibling chain includes both node widths and the gaps added
   by the current implementation.

These tests cover the width helpers only. `compute_layout` and `drawing_size`
are still unimplemented in `gui/tree_layout.py` and are not covered here.
