import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

from tiny_parser.errors import ParseError, TokenFormatError
from tiny_parser.parser import Parser
from tiny_parser.scan_helper import scan_source
from tiny_parser.syntax_tree import save_tree_text
from tiny_parser.token_reader import read_tokens
from .tree_view import TreeView


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("TINY Parser")
        self.geometry("1100x650")
        self.minsize(700, 400)
        self.last_root = None          
        self._build_ui()

    def _build_ui(self):
        left = tk.Frame(self)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=8, pady=8)

        tk.Label(left, text="Input: tokens (value, TYPE)\nor TINY source code to scan",
                 justify=tk.LEFT).pack(anchor="w")
        self.input_box = scrolledtext.ScrolledText(left, width=32, height=26)
        self.input_box.pack(fill=tk.Y, expand=True)

        btns = tk.Frame(left)
        btns.pack(pady=6)
        tk.Button(btns, text="Load File", width=10, command=self.load_file).grid(row=0, column=0, padx=3, pady=2)
        tk.Button(btns, text="Scan Code", width=10, command=self.scan_code).grid(row=0, column=1, padx=3, pady=2)
        tk.Button(btns, text="Parse", width=10, command=self.run_parse).grid(row=0, column=2, padx=3, pady=2)
        tk.Button(btns, text="Save Tree", width=10, command=self.save_tree).grid(row=1, column=0, padx=3, pady=2)
        tk.Button(btns, text="Clear", width=10, command=self.clear).grid(row=1, column=1, padx=3, pady=2)

        self.status = tk.Label(left, text="", font=("Arial", 11, "bold"))
        self.status.pack(pady=4)

        self.tree_view = TreeView(self)
        self.tree_view.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=8, pady=8)

    # ---------------- actions ----------------
    def load_file(self):
        path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt *.tiny"), ("All", "*.*")])
        if not path:                       # user pressed Cancel / chose nothing
            messagebox.showwarning("No file", "No file was selected.")
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
        except (OSError, UnicodeDecodeError) as e:
            messagebox.showerror("Error", f"Cannot read file as text:\n{e}")
            return
        self.input_box.delete("1.0", tk.END)
        self.input_box.insert(tk.END, content)
        self._set_status("File loaded", "black")

    def scan_code(self):
        """Turn TINY source code in the box into 'value, type' tokens."""
        source = self.input_box.get("1.0", tk.END)
        if not source.strip():
            self._set_status("Nothing to scan: input is empty", "red")
            return
        token_text, errors = scan_source(source)
        if errors:
            details = "\n".join(f"line {line}: {msg}" for line, msg in errors)
            self._set_status(f"Scan failed: {len(errors)} lexical error(s)", "red")
            messagebox.showerror(
                "Lexical errors",
                details + "\n\n(Scan Code expects TINY source code, not a token list.)",
            )
            return
        self.input_box.delete("1.0", tk.END)
        self.input_box.insert(tk.END, token_text)
        self._set_status("Scanned: tokens ready, press Parse", "blue")

    def run_parse(self):
        text = self.input_box.get("1.0", tk.END)
        try:
            tokens = read_tokens(text)
            root = Parser(tokens).parse()
        except (TokenFormatError, ParseError) as e:
            self._reject(f"Rejected: {e}")
            return
        except RecursionError:
            self._reject("Rejected: program is nested too deeply")
            return
        self.last_root = root
        self._set_status("Accepted", "green")
        self.tree_view.draw(root)

    def save_tree(self):
        if self.last_root is None:
            messagebox.showwarning("No tree", "Parse an accepted program first.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".txt", filetypes=[("Text files", "*.txt")],
            title="Save syntax tree as text",
        )
        if not path:
            return
        try:
            save_tree_text(self.last_root, path)
        except OSError as e:
            messagebox.showerror("Error", f"Cannot save file:\n{e}")
            return
        self._set_status("Tree saved", "black")

    def clear(self):
        self.input_box.delete("1.0", tk.END)
        self.tree_view.draw(None)
        self.last_root = None
        self._set_status("", "black")

    # ---------------- helpers ----------------
    def _reject(self, message):
        self.last_root = None
        self.tree_view.draw(None)
        self._set_status(message, "red")

    def _set_status(self, text, color):
        self.status.config(text=text, fg=color, wraplength=260)
