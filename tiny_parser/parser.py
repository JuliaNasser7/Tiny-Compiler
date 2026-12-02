"""Recursive descent parser for TINY.

Grammar: see docs/grammar_ebnf.md
Tree shape:
  - statements are rectangles, linked left-to-right through .sibling
  - expressions are ovals, attached below their parent through .children
"""
from .errors import ParseError
from .syntax_tree import Node


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def current(self):
        """Current token, or None at end of input."""
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def current_type(self):
        tok = self.current()
        return tok.type if tok else None

    def match(self, expected_type):
        """Consume the current token if it has expected_type, else raise ParseError."""
        tok = self.current()
        if tok is None or tok.type != expected_type:
            found = f"'{tok.value}' ({tok.type})" if tok else "end of input"
            raise ParseError(f"expected {expected_type}, found {found}", self.pos)
        self.pos += 1
        return tok

    def parse(self):
        """Parse the full token list and return the root Node.
        Raises ParseError if the program is not valid TINY."""
        root = self.program()
        if self.current() is not None:
            raise ParseError(
                f"unexpected token '{self.current().value}' ({self.current().type})",
                self.pos,
            )
        return root

    # ------------------------------------------------------------------
    # Statements
    # ------------------------------------------------------------------
    def program(self):
        # program -> stmt_sequence
        return self.stmt_sequence()

    def stmt_sequence(self):
        # stmt_sequence -> statement { ";" statement }
        first = self.statement()
        last = first
        while self.current_type() == "SEMICOLON":
            self.match("SEMICOLON")
            node = self.statement()
            last.sibling = node
            last = node
        return first

    def statement(self):
        # statement -> if | repeat | assign | read | write
        t = self.current_type()
        if t == "IF":
            return self.if_stmt()
        if t == "REPEAT":
            return self.repeat_stmt()
        if t == "IDENTIFIER":
            return self.assign_stmt()
        if t == "READ":
            return self.read_stmt()
        if t == "WRITE":
            return self.write_stmt()
        found = f"'{self.current().value}' ({t})" if self.current() else "end of input"
        raise ParseError(f"expected a statement, found {found}", self.pos)

    def if_stmt(self):
        # if_stmt -> "if" exp "then" stmt_sequence [ "else" stmt_sequence ] "end"
        self.match("IF")
        test = self.exp()
        self.match("THEN")
        then_part = self.stmt_sequence()
        children = [test, then_part]
        if self.current_type() == "ELSE":
            self.match("ELSE")
            children.append(self.stmt_sequence())
        self.match("END")
        return Node("if", "rect", children)

    def repeat_stmt(self):
        # repeat_stmt -> "repeat" stmt_sequence "until" exp
        self.match("REPEAT")
        body = self.stmt_sequence()
        self.match("UNTIL")
        test = self.exp()
        return Node("repeat", "rect", [body, test])

    def assign_stmt(self):
        # assign_stmt -> IDENTIFIER ":=" exp
        name = self.match("IDENTIFIER")
        self.match("ASSIGN")
        value = self.exp()
        return Node(f"assign ({name.value})", "rect", [value])

    def read_stmt(self):
        # read_stmt -> "read" IDENTIFIER
        self.match("READ")
        name = self.match("IDENTIFIER")
        return Node(f"read ({name.value})", "rect")

    def write_stmt(self):
        # write_stmt -> "write" exp
        self.match("WRITE")
        value = self.exp()
        return Node("write", "rect", [value])

    # ------------------------------------------------------------------
    # Expressions
    # ------------------------------------------------------------------
    def exp(self):
        # exp -> simple_exp [ ("<" | "=") simple_exp ]
        node = self.simple_exp()
        if self.current_type() in ("LESSTHAN", "EQUAL"):
            op = self.match(self.current_type())
            right = self.simple_exp()
            node = Node(f"op ({op.value})", "oval", [node, right])
        return node

    def simple_exp(self):
        # simple_exp -> term { ("+" | "-") term }   (left-associative)
        node = self.term()
        while self.current_type() in ("PLUS", "MINUS"):
            op = self.match(self.current_type())
            right = self.term()
            node = Node(f"op ({op.value})", "oval", [node, right])
        return node

    def term(self):
        # term -> factor { ("*" | "/") factor }   (left-associative)
        node = self.factor()
        while self.current_type() in ("MULT", "DIV"):
            op = self.match(self.current_type())
            right = self.factor()
            node = Node(f"op ({op.value})", "oval", [node, right])
        return node

    def factor(self):
        # factor -> NUMBER | IDENTIFIER | "(" exp ")"
        t = self.current_type()
        if t == "NUMBER":
            return Node(f"const ({self.match('NUMBER').value})", "oval")
        if t == "IDENTIFIER":
            return Node(f"id ({self.match('IDENTIFIER').value})", "oval")
        if t == "OPENBRACKET":
            self.match("OPENBRACKET")
            node = self.exp()
            self.match("CLOSEDBRACKET")
            return node
        found = f"'{self.current().value}' ({t})" if self.current() else "end of input"
        raise ParseError(f"expected a number, identifier or '(', found {found}", self.pos)
