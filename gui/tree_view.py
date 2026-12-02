"""Draws the syntax tree on a Tkinter canvas.  Owner: Member 5

Rectangles for statements (shape == "rect"), ovals for expressions ("oval").
Children go below the parent; siblings go to the right, joined by a horizontal line.
"""
import tkinter as tk

from tiny_parser.syntax_tree import iter_nodes
from .tree_layout import NODE_W, NODE_H, compute_layout, drawing_size


class TreeView(tk.Canvas):
    def __init__(self, master, **kwargs):
        super().__init__(master, bg="white", **kwargs)
        self._add_scrollbars(master)

    def _add_scrollbars(self, master):
        """TODO (Member 2): add horizontal and vertical scrollbars and link them
        to this canvas (xscrollcommand / yscrollcommand)."""
        pass

    def draw(self, root):
        """Clear the canvas and draw the tree starting at `root`.

        TODO (Member 2):
          1. self.delete("all")
          2. positions = compute_layout(root)
             (Member 1 may not be done yet: use fake positions to start,
              e.g. x = index * 100, y = depth * 80)
          3. Draw the LINES first so shapes sit on top:
               for each node: line to each child, and line to node.sibling
          4. Draw the SHAPES: create_rectangle or create_oval of size
             NODE_W x NODE_H centered at positions[node], then create_text
             with node.label in the middle.
          5. width, height = drawing_size(positions)
             self.config(scrollregion=(0, 0, width, height))
        """
        raise NotImplementedError
