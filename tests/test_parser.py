"""Tests for tiny_parser/parser.py.

`check(text)` parses an inline token list; `parse_file(name)` parses a file
from tests/samples/ (see tests/samples/README.md).
"""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from tiny_parser.errors import ParseError, TokenFormatError
from tiny_parser.parser import Parser
from tiny_parser.syntax_tree import iter_nodes, tree_to_text
from tiny_parser.token_reader import read_tokens, read_tokens_from_file

SAMPLES = os.path.join(os.path.dirname(__file__), "samples")

VALID_FILES = [
    "factorial.txt", "if_else.txt", "nested_if.txt", "nested_repeat.txt",
    "parentheses.txt", "single_statement.txt", "all_operators.txt",
]
INVALID_FILES = [
    "invalid_missing_end.txt", "invalid_missing_until.txt", "invalid_missing_then.txt",
    "invalid_assign_no_exp.txt", "invalid_trailing_semicolon.txt",
    "invalid_unbalanced_bracket.txt", "invalid_bad_type.txt",
]


def check(text):
    """Parse an inline token list and return the root node."""
    return Parser(read_tokens(text)).parse()


def parse_file(name):
    return Parser(read_tokens_from_file(os.path.join(SAMPLES, name))).parse()


# ---------- sample files ----------
@pytest.mark.parametrize("name", VALID_FILES)
def test_valid_sample_accepted(name):
    assert parse_file(name) is not None


@pytest.mark.parametrize("name", INVALID_FILES)
def test_invalid_sample_rejected(name):
    with pytest.raises((ParseError, TokenFormatError)):
        parse_file(name)


# ---------- tree shape ----------
def test_factorial_tree_matches_spec_figure():
    expected = """read (x)
if
  op (<)
    const (0)
    id (x)
  assign (fact)
    const (1)
  repeat
    assign (fact)
      op (*)
        id (fact)
        id (x)
    assign (x)
      op (-)
        id (x)
        const (1)
    op (=)
      id (x)
      const (0)
  write
    id (fact)"""
    assert tree_to_text(parse_file("factorial.txt")) == expected


def test_single_read():
    assert check("read,READ\nx,IDENTIFIER").label == "read (x)"


def test_assign_with_parentheses():
    root = check("x,IDENTIFIER\n:=,ASSIGN\n(,OPENBRACKET\n1,NUMBER\n+,PLUS\n2,NUMBER\n),CLOSEDBRACKET\n*,MULT\n3,NUMBER")
    assert root.label == "assign (x)"
    assert root.children[0].label == "op (*)"          # * binds tighter than the bracketed +
    assert root.children[0].children[0].label == "op (+)"


def test_if_else_has_three_children():
    root = parse_file("if_else.txt").sibling            # first statement is `read x`
    assert root.label == "if" and len(root.children) == 3


def test_if_without_else_has_two_children():
    root = check("if,IF\nx,IDENTIFIER\nthen,THEN\nread,READ\nx,IDENTIFIER\nend,END")
    assert len(root.children) == 2


def test_repeat_children_are_body_and_test():
    root = check("repeat,REPEAT\nread,READ\nx,IDENTIFIER\nuntil,UNTIL\nx,IDENTIFIER\n=,EQUAL\n0,NUMBER")
    assert root.label == "repeat"
    assert root.children[0].label == "read (x)" and root.children[1].label == "op (=)"


def test_left_associative_minus():
    root = check("write,WRITE\n1,NUMBER\n-,MINUS\n2,NUMBER\n-,MINUS\n3,NUMBER")
    top = root.children[0]
    assert top.label == "op (-)" and top.children[0].label == "op (-)"   # (1-2)-3


def test_precedence_mult_over_plus():
    top = check("write,WRITE\n1,NUMBER\n+,PLUS\n2,NUMBER\n*,MULT\n3,NUMBER").children[0]
    assert top.label == "op (+)" and top.children[1].label == "op (*)"


def test_statements_linked_as_siblings():
    root = check("read,READ\nx,IDENTIFIER\n;,SEMICOLON\nwrite,WRITE\nx,IDENTIFIER")
    assert root.sibling is not None and root.sibling.label == "write"


def test_shapes():
    nodes = list(iter_nodes(parse_file("factorial.txt")))
    assert all(n.shape == "rect" for n in nodes if n.label.split(" ")[0] in ("read", "assign", "write", "if", "repeat"))
    assert all(n.shape == "oval" for n in nodes if n.label.startswith(("op", "id", "const")))


def test_scanner_style_types_accepted():
    assert check("read, read\nx, Identifier").label == "read (x)"


# ---------- invalid programs ----------
def test_missing_end_rejected():
    with pytest.raises(ParseError):
        parse_file("invalid_missing_end.txt")


def test_assign_without_expression_rejected():
    with pytest.raises(ParseError):
        check("x,IDENTIFIER\n:=,ASSIGN\n;,SEMICOLON")


def test_trailing_semicolon_rejected():
    with pytest.raises(ParseError):
        check("read,READ\nx,IDENTIFIER\n;,SEMICOLON")


def test_unbalanced_bracket_rejected():
    with pytest.raises(ParseError):
        check("write,WRITE\n(,OPENBRACKET\n1,NUMBER")


def test_extra_tokens_after_program_rejected():
    with pytest.raises(ParseError):
        check("read,READ\nx,IDENTIFIER\nend,END")


def test_program_starting_with_number_rejected():
    with pytest.raises(ParseError):
        check("5,NUMBER")


def test_error_message_names_expected_and_found():
    with pytest.raises(ParseError, match="expected END"):
        parse_file("invalid_missing_end.txt")


def test_parse_error_carries_token_index():
    with pytest.raises(ParseError) as info:
        check("x,IDENTIFIER\n:=,ASSIGN\n;,SEMICOLON")
    assert info.value.token_index == 2


def test_spec_pdf_sample_without_number_is_rejected():
    # The PDF's token list is missing `1,NUMBER` after `fact :=`.
    text = open(os.path.join(SAMPLES, "factorial.txt")).read().replace("1,NUMBER\n;,SEMICOLON\nrepeat", ";,SEMICOLON\nrepeat")
    with pytest.raises(ParseError):
        check(text)
