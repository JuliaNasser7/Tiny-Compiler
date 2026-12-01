"""Main window.  Owner: Member 4"""
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

from tiny_parser.errors import ParseError, TokenFormatError
from tiny_parser.parser import Parser
from tiny_parser.syntax_tree import tree_to_text
from tiny_parser.token_reader import read_tokens
from .tree_view import TreeView


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("TINY Parser")
        self.geometry("1000x650")
        self._build_ui()

    def _build_ui(self):
        left = tk.Frame(self)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=8, pady=8)

        tk.Label(left, text="Tokens (value, TYPE)").pack(anchor="w")
        self.input_box = scrolledtext.ScrolledText(left, width=32, height=28)
        self.input_box.pack(fill=tk.Y, expand=True)

        btns = tk.Frame(left)
        btns.pack(pady=6)
        tk.Button(btns, text="Load File", command=self.load_file).pack(side=tk.LEFT, padx=3)
        tk.Button(btns, text="Parse", command=self.run_parse).pack(side=tk.LEFT, padx=3)
        tk.Button(btns, text="Clear", command=self.clear).pack(side=tk.LEFT, padx=3)

        self.status = tk.Label(left, text="", font=("Arial", 11, "bold"))
        self.status.pack(pady=4)

        self.tree_view = TreeView(self)
        self.tree_view.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=8, pady=8)

    def load_file(self):
        path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All", "*.*")])
        if not path:                       # user pressed Cancel / chose nothing
            messagebox.showwarning("No file", "No file was selected.")
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                self.input_box.delete("1.0", tk.END)
                self.input_box.insert(tk.END, f.read())
        except OSError as e:
            messagebox.showerror("Error", f"Cannot open file:\n{e}")

    def run_parse(self):
        text = self.input_box.get("1.0", tk.END)
        try:
            tokens = read_tokens(text)
            root = Parser(tokens).parse()
        except (TokenFormatError, ParseError) as e:
            self._set_status(f"Rejected: {e}", "red")
            return
        self._set_status("Accepted", "green")
        try:
            self.tree_view.draw(root)
        except NotImplementedError:
            # Fallback until tree drawing is done
            messagebox.showinfo("Syntax tree (text)", tree_to_text(root))

    def clear(self):
        self.input_box.delete("1.0", tk.END)
        self.tree_view.delete("all")
        self._set_status("", "black")

    def _set_status(self, text, color):
        self.status.config(text=text, fg=color, wraplength=260)
