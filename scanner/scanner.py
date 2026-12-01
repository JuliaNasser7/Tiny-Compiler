"""
TINY language scanner (Phase 1) 

Usage:
    python scanner.py input.tiny [output.txt]
    python scanner.py            (prompts for the file paths)
"""
import sys
from enum import Enum, auto
from collections import namedtuple

DIGITS = "0123456789"
LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
WHITESPACE = " \t\r\n"


class TokenType(Enum):
    """Value = display name written to the output file."""
    SEMICOLON = "semicolon"
    IF = "if"
    THEN = "then"
    ELSE = "else"
    END = "end"
    REPEAT = "repeat"
    UNTIL = "until"
    IDENTIFIER = "Identifier"
    ASSIGN = "assign"
    READ = "read"
    WRITE = "write"
    LESSTHAN = "lessthan"
    EQUAL = "equal"
    PLUS = "plus"
    MINUS = "minus"
    MULT = "mult"
    DIV = "div"
    OPENBRACKET = "openbracket"
    CLOSEDBRACKET = "closedbracket"
    NUMBER = "number"
    ERROR = "error"
    EOF = "EOF"


class State(Enum):
    START = auto()
    INNUM = auto()
    INID = auto()
    INASSIGN = auto()
    INCOMMENT = auto()
    DONE = auto()
    ERROR = auto()


RESERVED_WORDS = {
    "if": TokenType.IF,
    "then": TokenType.THEN,
    "else": TokenType.ELSE,
    "end": TokenType.END,
    "repeat": TokenType.REPEAT,
    "until": TokenType.UNTIL,
    "read": TokenType.READ,
    "write": TokenType.WRITE,
}

# DFA for all special symbols except assignment
SPECIAL_SYMBOLS = {
    ";": TokenType.SEMICOLON,
    "<": TokenType.LESSTHAN,
    "=": TokenType.EQUAL,
    "+": TokenType.PLUS,
    "-": TokenType.MINUS,
    "*": TokenType.MULT,
    "/": TokenType.DIV,
    "(": TokenType.OPENBRACKET,
    ")": TokenType.CLOSEDBRACKET,
}

Token = namedtuple("Token", ["value", "type", "line"])


class Scanner:
    def __init__(self, source):
        self.src = source
        self.pos = 0
        self.line = 1
        self.errors = []  # list of (line, message)

    # ---- character helpers (one-character lookahead = "ungetNextChar") ----
    def _peek(self):
        return self.src[self.pos] if self.pos < len(self.src) else ""

    def _advance(self):
        c = self._peek()
        if c:
            self.pos += 1
            if c == "\n":
                self.line += 1
        return c

    def _error(self, line, lexeme, message):
        self.errors.append((line, message))
        return Token(lexeme, TokenType.ERROR, line)

    # ---- getToken: returns the next token from the input ----
    def get_token(self):
        state = State.START
        lexeme = ""
        ttype = None
        err_msg = ""
        start_line = self.line

        while state not in (State.DONE, State.ERROR):
            c = self._peek()

            if state == State.START:
                start_line = self.line
                if c == "":
                    return Token("", TokenType.EOF, self.line)
                if c in WHITESPACE:
                    self._advance()                      # stay in START
                elif c in DIGITS:
                    lexeme += self._advance()
                    state = State.INNUM
                elif c in LETTERS:
                    lexeme += self._advance()
                    state = State.INID
                elif c == ":":
                    lexeme += self._advance()
                    state = State.INASSIGN
                elif c == "{":
                    self._advance()
                    state = State.INCOMMENT
                elif c in SPECIAL_SYMBOLS:
                    lexeme += self._advance()
                    ttype = SPECIAL_SYMBOLS[lexeme]
                    state = State.DONE
                else:                                    # "other"
                    lexeme += self._advance()
                    err_msg = ("unmatched '}'" if lexeme == "}"
                               else f"illegal character '{lexeme}'")
                    state = State.ERROR

            elif state == State.INCOMMENT:
                if c == "":
                    err_msg = "unterminated comment (missing '}')"
                    lexeme = "{"
                    state = State.ERROR
                elif c == "}":
                    self._advance()
                    state = State.START                  # comment closed
                else:
                    self._advance()                      # any other char

            elif state == State.INNUM:
                if c and c in DIGITS:
                    lexeme += self._advance()
                else:                                    # [other] -> back up
                    ttype = TokenType.NUMBER
                    state = State.DONE

            elif state == State.INID:
                if c and c in LETTERS:
                    lexeme += self._advance()
                else:                                    # [other] -> back up
                    ttype = RESERVED_WORDS.get(lexeme, TokenType.IDENTIFIER)
                    state = State.DONE

            elif state == State.INASSIGN:
                if c == "=":
                    lexeme += self._advance()
                    ttype = TokenType.ASSIGN
                    state = State.DONE
                else:                                    # lone ':' -> error
                    err_msg = "':' must be followed by '=' (expected ':=')"
                    state = State.ERROR

        if state == State.ERROR:
            return self._error(start_line, lexeme, err_msg)
        return Token(lexeme, ttype, start_line)

    def tokenize(self):
        tokens = []
        while True:
            tok = self.get_token()
            if tok.type == TokenType.EOF:
                break
            tokens.append(tok)
        return tokens


def format_token(tok):
    return f"{tok.value}, {tok.type.value}"


def main():
    interactive = len(sys.argv) < 2

    if not interactive:
        in_path = sys.argv[1]
        out_path = sys.argv[2] if len(sys.argv) >= 3 else "tokens.txt"
    else:
        in_path = input("Path of TINY source file: ").strip().strip('"')
        out_path = input("Output file [tokens.txt]: ").strip().strip('"') or "tokens.txt"

    try:
        with open(in_path, "r", encoding="utf-8") as f:
            source = f.read()
    except OSError as e:
        print(f"Cannot open input file: {e}")
        if interactive:
            input("\nPress Enter to exit...")
        sys.exit(1)

    scanner = Scanner(source)
    tokens = scanner.tokenize()

    with open(out_path, "w", encoding="utf-8") as f:
        for tok in tokens:
            f.write(format_token(tok) + "\n")

    for tok in tokens:
        print(format_token(tok))

    if scanner.errors:
        print(f"\n{len(scanner.errors)} lexical error(s):")
        for line, msg in scanner.errors:
            print(f"  line {line}: {msg}")
    print(f"\nTokens written to {out_path}")

    if interactive:
        input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
