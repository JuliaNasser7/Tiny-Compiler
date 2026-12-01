"""Draws the syntax tree on a Tkinter canvas.  Owner: Member 5

Rectangles for statements (shape == "rect"), ovals for expressions ("oval").
Children go below the parent; siblings go to the right, joined by a horizontal line.
"""
import tkinter as tk


class TreeView(tk.Canvas):
    def __init__(self, master, **kwargs):
        super().__init__(master, bg="white", **kwargs)

    def draw(self, root):
        """Clear the canvas and draw the tree starting at `root`."""
        self.delete("all")
        # TODO: 1) compute x/y positions for each node (layout)
        #       2) draw lines, then shapes + labels
        #       3) set scrollregion so large trees can be scrolled
        raise NotImplementedError
