"""Main window and controls for the TINY parser GUI. Owner: Member 3."""
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk

from tiny_parser.errors import ParseError, TokenFormatError
from tiny_parser.parser import Parser
from tiny_parser.syntax_tree import save_tree_text, tree_to_text
from tiny_parser.token_reader import read_tokens
from .tree_view import TreeView


class MainWindow(tk.Tk):
    BG = "#f3f6fb"
    CARD = "#ffffff"
    INK = "#17243a"
    MUTED = "#65738a"
    BLUE = "#2864dc"
    GREEN = "#16835d"
    RED = "#c0444b"

    def __init__(self):
        super().__init__()
        self.title("TINY Compiler | Parser Studio")
        self.geometry("1180x760")
        self.minsize(860, 600)
        self.configure(bg=self.BG)
        self.root_node = None
        self._configure_style()
        self._build_ui()

    def _configure_style(self):
        style = ttk.Style(self)
        if "clam" in style.theme_names():
            style.theme_use("clam")

        style.configure("App.TFrame", background=self.BG)
        style.configure(
            "Card.TFrame", background=self.CARD, relief="solid", borderwidth=1,
        )
        style.configure("Eyebrow.TLabel", background=self.BG, foreground=self.BLUE,
                        font=("Segoe UI", 9, "bold"))
        style.configure("Title.TLabel", background=self.BG, foreground=self.INK,
                        font=("Segoe UI", 23, "bold"))
        style.configure("Subtitle.TLabel", background=self.BG, foreground=self.MUTED,
                        font=("Segoe UI", 10))
        style.configure("PanelTitle.TLabel", background=self.CARD, foreground=self.INK,
                        font=("Segoe UI", 12, "bold"))
        style.configure("PanelHint.TLabel", background=self.CARD, foreground=self.MUTED,
                        font=("Segoe UI", 9))
        style.configure("Footer.TLabel", background=self.BG, foreground=self.MUTED,
                        font=("Segoe UI", 9))
        style.configure("NeutralStatus.TLabel", background=self.BG, foreground=self.MUTED,
                        font=("Segoe UI", 9, "bold"))
        style.configure("GoodStatus.TLabel", background=self.BG, foreground=self.GREEN,
                        font=("Segoe UI", 9, "bold"))
        style.configure("BadStatus.TLabel", background=self.BG, foreground=self.RED,
                        font=("Segoe UI", 9, "bold"))
        style.configure("TButton", font=("Segoe UI", 9, "bold"), padding=(12, 9),
                        background="#e9eef7", foreground=self.INK, borderwidth=0)
        style.map("TButton", background=[("active", "#dce5f4")])
        style.configure("Primary.TButton", background=self.BLUE, foreground="#ffffff")
        style.map("Primary.TButton", background=[("active", "#1f53bd")],
                  foreground=[("disabled", "#ffffff")])

    def _build_ui(self):
        page = ttk.Frame(self, style="App.TFrame", padding=(24, 20, 24, 12))
        page.grid(row=0, column=0, sticky="nsew")
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        page.columnconfigure(0, weight=1)
        page.rowconfigure(1, weight=1)

        header = ttk.Frame(page, style="App.TFrame")
        header.grid(row=0, column=0, sticky="ew", pady=(0, 18))
        ttk.Label(header, text="TINY COMPILER  /  FRONT END", style="Eyebrow.TLabel").pack(anchor="w")
        ttk.Label(header, text="Parser Studio", style="Title.TLabel").pack(anchor="w", pady=(3, 1))
        ttk.Label(
            header,
            text="Validate scanner tokens and inspect the program syntax tree.",
            style="Subtitle.TLabel",
        ).pack(anchor="w")

        workspace = ttk.Frame(page, style="App.TFrame")
        workspace.grid(row=1, column=0, sticky="nsew")
        workspace.columnconfigure(0, weight=0, minsize=365)
        workspace.columnconfigure(1, weight=1, minsize=340)
        workspace.rowconfigure(0, weight=1)

        input_card = ttk.Frame(workspace, style="Card.TFrame", padding=16)
        input_card.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        input_card.columnconfigure(0, weight=1)
        input_card.rowconfigure(2, weight=1)
        ttk.Label(input_card, text="Token input", style="PanelTitle.TLabel").grid(
            row=0, column=0, sticky="w")
        ttk.Label(input_card, text="One token per line | value, TYPE",
                  style="PanelHint.TLabel").grid(row=1, column=0, sticky="w", pady=(3, 12))

        self.input_box = scrolledtext.ScrolledText(
            input_card,
            width=38,
            height=28,
            wrap=tk.NONE,
            font=("Consolas", 10),
            bg="#fbfcfe",
            fg="#26354c",
            insertbackground=self.BLUE,
            selectbackground="#cbdcff",
            selectforeground=self.INK,
            relief="flat",
            borderwidth=0,
            padx=12,
            pady=12,
            undo=True,
        )
        self.input_box.grid(row=2, column=0, sticky="nsew")

        actions = ttk.Frame(input_card, style="Card.TFrame")
        actions.grid(row=3, column=0, sticky="ew", pady=(12, 0))
        for column in range(2):
            actions.columnconfigure(column, weight=1)
        ttk.Button(actions, text="Load file", command=self.load_file).grid(
            row=0, column=0, sticky="ew", padx=(0, 5), pady=(0, 5))
        ttk.Button(actions, text="Parse tokens", command=self.run_parse,
                   style="Primary.TButton").grid(
            row=0, column=1, sticky="ew", padx=(5, 0), pady=(0, 5))
        ttk.Button(actions, text="Save tree as text", command=self.save_tree).grid(
            row=1, column=0, sticky="ew", padx=(0, 5))
        ttk.Button(actions, text="Clear", command=self.clear).grid(
            row=1, column=1, sticky="ew", padx=(5, 0))

        tree_card = ttk.Frame(workspace, style="Card.TFrame", padding=16)
        tree_card.grid(row=0, column=1, sticky="nsew")
        tree_card.columnconfigure(0, weight=1)
        tree_card.rowconfigure(2, weight=1)
        ttk.Label(tree_card, text="Syntax tree", style="PanelTitle.TLabel").grid(
            row=0, column=0, sticky="w")
        ttk.Label(tree_card, text="Statements and expressions appear here after parsing.",
                  style="PanelHint.TLabel").grid(row=1, column=0, sticky="w", pady=(3, 12))
        self.tree_view = TreeView(tree_card, highlightthickness=0)
        self.tree_view.grid(row=2, column=0, sticky="nsew")

        footer = ttk.Frame(page, style="App.TFrame")
        footer.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        self.status = ttk.Label(footer, text="Ready", style="NeutralStatus.TLabel")
        self.status.pack(side=tk.LEFT)
        ttk.Label(footer, text="TINY - Recursive descent parser", style="Footer.TLabel").pack(
            side=tk.RIGHT)

    def load_file(self):
        path = filedialog.askopenfilename(
            title="Open token file",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                contents = f.read()
            self.input_box.delete("1.0", tk.END)
            self.input_box.insert(tk.END, contents)
            self.root_node = None
            self.tree_view.delete("all")
            self._set_status("Ready", "neutral")
        except (OSError, UnicodeError) as e:
            messagebox.showerror("Could not open file", str(e), parent=self)

    def run_parse(self):
        text = self.input_box.get("1.0", tk.END)
        try:
            tokens = read_tokens(text)
            root = Parser(tokens).parse()
        except (TokenFormatError, ParseError) as e:
            self.root_node = None
            self.tree_view.delete("all")
            token_index = getattr(e, "token_index", None)
            where = f"Token {token_index + 1}: " if token_index is not None else ""
            self._set_status("Input rejected - see error details", "error")
            messagebox.showerror(
                "Parse rejected",
                f"The token input could not be parsed.\n\n{where}{e}",
                parent=self,
            )
            return

        self.root_node = root
        self.tree_view.delete("all")
        try:
            self.tree_view.draw(root)
        except NotImplementedError:
            # Keep parsing usable while the separate tree drawing work is underway.
            messagebox.showinfo("Syntax tree (text)", tree_to_text(root), parent=self)
        self._set_status("Accepted", "success")

    def clear(self):
        self.input_box.delete("1.0", tk.END)
        self.tree_view.delete("all")
        self.root_node = None
        self._set_status("Ready", "neutral")

    def save_tree(self):
        if self.root_node is None:
            messagebox.showinfo(
                "No syntax tree", "Parse a valid token list before saving the tree.", parent=self,
            )
            return
        path = filedialog.asksaveasfilename(
            title="Save syntax tree",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )
        if not path:
            return
        try:
            save_tree_text(self.root_node, path)
        except OSError as e:
            messagebox.showerror("Could not save file", str(e), parent=self)
        else:
            self._set_status("Syntax tree saved", "success")

    def _set_status(self, text, state):
        style = {
            "neutral": "NeutralStatus.TLabel",
            "success": "GoodStatus.TLabel",
            "error": "BadStatus.TLabel",
        }.get(state, "NeutralStatus.TLabel")
        self.status.configure(text=text, style=style)
