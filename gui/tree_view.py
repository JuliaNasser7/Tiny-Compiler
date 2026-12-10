"""Draws the syntax tree on a Tkinter canvas.  Owner: Member 2

Rectangles for statements (shape == "rect"), ovals for expressions ("oval").
Children go below the parent; siblings go to the right, joined by a horizontal line.
"""
import tkinter as tk
from tkinter import font as tkfont

from tiny_parser.syntax_tree import iter_nodes
from .tree_layout import MARGIN, NODE_H, NODE_W, compute_layout, drawing_size

LINE_COLOR = "#333333"
RECT_FILL = "#f7f9fc"
OVAL_FILL = "#fffdf5"
BORDER_COLOR = "#2c3e50"
TEXT_COLOR = "#111111"


class TreeView(tk.Canvas):
    def __init__(self, master, **kwargs):
        super().__init__(master, bg="white", highlightthickness=0, **kwargs)
        self._node_font = tkfont.Font(family="Arial", size=9)
        self._add_scrollbars(master)
        self._bind_mousewheel()

    def _add_scrollbars(self, master):
        """Add horizontal and vertical scrollbars linked to this canvas."""
        self.hbar = tk.Scrollbar(master, orient=tk.HORIZONTAL, command=self.xview)
        self.vbar = tk.Scrollbar(master, orient=tk.VERTICAL, command=self.yview)
        self.configure(
            xscrollcommand=self.hbar.set,
            yscrollcommand=self.vbar.set,
        )
        self.hbar.pack(side=tk.BOTTOM, fill=tk.X)
        self.vbar.pack(side=tk.RIGHT, fill=tk.Y)

    def _bind_mousewheel(self):
        self.bind("<MouseWheel>", self._on_mousewheel)
        self.bind("<Shift-MouseWheel>", self._on_shift_mousewheel)
        self.bind("<Button-4>", lambda _e: self.yview_scroll(-1, "units"))
        self.bind("<Button-5>", lambda _e: self.yview_scroll(1, "units"))

    def _on_mousewheel(self, event):
        if event.delta:
            self.yview_scroll(int(-event.delta / 120) or (-1 if event.delta > 0 else 1), "units")

    def _on_shift_mousewheel(self, event):
        if event.delta:
            self.xview_scroll(int(-event.delta / 120) or (-1 if event.delta > 0 else 1), "units")

    def _node_box_size(self, node):
        text_w = self._node_font.measure(node.label)
        padding = 24 if node.shape == "oval" else 16
        width = max(NODE_W, text_w + padding)
        return width, NODE_H

    def draw(self, root):
        """Clear the canvas and draw the tree starting at `root`."""
        self.delete("all")
        if root is None:
            self.config(scrollregion=(0, 0, 0, 0))
            return

        positions = compute_layout(root)
        nodes = list(iter_nodes(root))

        # Draw connector lines first so shapes sit cleanly on top.
        for node in nodes:
            x, y = positions[node]
            for child in node.children:
                cx, cy = positions[child]
                self.create_line(x, y, cx, cy, width=1.5, fill=LINE_COLOR)
            if node.sibling is not None:
                sx, sy = positions[node.sibling]
                self.create_line(x, y, sx, sy, width=1.5, fill=LINE_COLOR)

        # Draw node shapes and centered labels.
        for node in nodes:
            x, y = positions[node]
            w, h = self._node_box_size(node)
            x0, y0 = x - w / 2, y - h / 2
            x1, y1 = x + w / 2, y + h / 2

            if node.shape == "rect":
                self.create_rectangle(
                    x0, y0, x1, y1,
                    fill=RECT_FILL, outline=BORDER_COLOR, width=1.5,
                )
            else:
                self.create_oval(
                    x0, y0, x1, y1,
                    fill=OVAL_FILL, outline=BORDER_COLOR, width=1.5,
                )

            self.create_text(
                x, y,
                text=node.label,
                font=self._node_font,
                fill=TEXT_COLOR,
            )

        width, height = drawing_size(positions)
        bbox = self.bbox("all")
        if bbox is not None:
            width = max(width, bbox[2] + MARGIN)
            height = max(height, bbox[3] + MARGIN)
        self.config(scrollregion=(0, 0, width, height))
        self.xview_moveto(0)
        self.yview_moveto(0)
