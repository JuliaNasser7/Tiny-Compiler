"""Reads 'value, TYPE' lines into Token objects.

Case-insensitive on TYPE, so scanner.py output ('Identifier', 'semicolon')
and the spec format ('IDENTIFIER', 'SEMICOLON') are both accepted.
"""
from collections import namedtuple

from .errors import TokenFormatError

Token = namedtuple("Token", ["value", "type"])

VALID_TYPES = {
    "SEMICOLON", "IF", "THEN", "ELSE", "END", "REPEAT", "UNTIL",
    "IDENTIFIER", "ASSIGN", "READ", "WRITE", "LESSTHAN", "EQUAL",
    "PLUS", "MINUS", "MULT", "DIV", "OPENBRACKET", "CLOSEDBRACKET", "NUMBER",
}


def parse_token_line(line, lineno):
    """Turn one 'value, TYPE' line into a Token."""
    if "," not in line:
        raise TokenFormatError(f"line {lineno}: expected 'value, TYPE'")
    value, ttype = line.rsplit(",", 1)
    value, ttype = value.strip(), ttype.strip().upper()
    if not value:
        raise TokenFormatError(f"line {lineno}: empty token value")
    if ttype == "ERROR":
        raise TokenFormatError(
            f"line {lineno}: '{value}' is a scanner error token "
            "(lexical error); fix the source code and scan it again"
        )
    if ttype not in VALID_TYPES:
        raise TokenFormatError(f"line {lineno}: unknown token type '{ttype}'")
    return Token(value, ttype)


def read_tokens(text):
    """Parse the whole input text (GUI textbox or file content)."""
    tokens = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        if line.strip():
            tokens.append(parse_token_line(line, lineno))
    if not tokens:
        raise TokenFormatError("input is empty")
    return tokens


def read_tokens_from_file(path):
    """Load tokens from a text file. Raises TokenFormatError on any problem."""
    if not path:
        raise TokenFormatError("no file selected")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return read_tokens(f.read())
    except OSError as e:
        raise TokenFormatError(f"cannot open file: {e}")
