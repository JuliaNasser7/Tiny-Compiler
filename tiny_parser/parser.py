"""Recursive descent parser for TINY.

Statements  -> Member 1  (program ... write_stmt)
Expressions -> Member 2  (exp ... factor)
Grammar: see docs/grammar_ebnf.md
"""
from .errors import ParseError
from .syntax_tree import Node


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers (done) ----
    def current(self):
        """Current token or None at end of input."""
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def current_type(self):
        tok = self.current()
        return tok.type if tok else None

    def match(self, expected_type):
        """Consume the current token if it has expected_type, else raise ParseError."""
        tok = self.current()
        if tok is None or tok.type != expected_type:
            found = tok.type if tok else "end of input"
            raise ParseError(f"expected {expected_type}, found {found}", self.pos)
        self.pos += 1
        return tok

    def parse(self):
        """Parse the full token list and return the root Node.
        Raises ParseError if the program is not valid TINY."""
        root = self.program()
        if self.current() is not None:
            raise ParseError(f"unexpected token '{self.current().value}'", self.pos)
        return root

    # ---- Member 1: statements ----
    def program(self):
        raise NotImplementedError  # TODO: return self.stmt_sequence()

    def stmt_sequence(self):
        raise NotImplementedError  # TODO: statement { ; statement } -> link with .sibling

    def statement(self):
        raise NotImplementedError  # TODO: choose by current_type()

    def if_stmt(self):
        raise NotImplementedError

    def repeat_stmt(self):
        raise NotImplementedError

    def assign_stmt(self):
        raise NotImplementedError

    def read_stmt(self):
        raise NotImplementedError

    def write_stmt(self):
        raise NotImplementedError

    # ---- Member 2: expressions ----
    def exp(self):
        raise NotImplementedError  # TODO: simple_exp [(< | =) simple_exp]

    def simple_exp(self):
        raise NotImplementedError  # TODO: term {(+ | -) term}, left-associative

    def term(self):
        raise NotImplementedError  # TODO: factor {(* | /) factor}, left-associative

    def factor(self):
        raise NotImplementedError  # TODO: NUMBER | IDENTIFIER | ( exp )
