"""Tests.  Owner: Member 5 (everyone adds cases for their part)."""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from tiny_parser.errors import ParseError, TokenFormatError
from tiny_parser.parser import Parser
from tiny_parser.token_reader import read_tokens, read_tokens_from_file

SAMPLES = os.path.join(os.path.dirname(__file__), "samples")


def parse_file(name):
    return Parser(read_tokens_from_file(os.path.join(SAMPLES, name))).parse()


# ---- token reader (works now) ----
def test_reader_accepts_both_cases():
    assert read_tokens("x, Identifier")[0].type == "IDENTIFIER"


def test_reader_rejects_unknown_type():
    with pytest.raises(TokenFormatError):
        read_tokens("x, BANANA")


def test_reader_rejects_empty_and_missing_file():
    with pytest.raises(TokenFormatError):
        read_tokens("")
    with pytest.raises(TokenFormatError):
        read_tokens_from_file("")


# ---- parser (passes once parser.py is implemented) ----
def test_factorial_accepted():
    assert parse_file("factorial.txt") is not None


def test_missing_end_rejected():
    with pytest.raises(ParseError):
        parse_file("invalid_missing_end.txt")


@pytest.mark.parametrize(
    ("sample", "accepted"),
    [
        ("factorial.txt", True),
        ("valid_read_write.txt", True),
        ("valid_assign_arithmetic.txt", True),
        ("valid_parentheses.txt", True),
        ("valid_comparison.txt", True),
        ("valid_if_else.txt", True),
        ("valid_repeat.txt", True),
        ("valid_nested_control.txt", True),
        ("valid_statement_sequence.txt", True),
        ("valid_left_associative.txt", True),
        ("valid_all_arithmetic.txt", True),
        ("invalid_missing_end.txt", False),
        ("invalid_missing_operand.txt", False),
        ("invalid_missing_semicolon.txt", False),
        ("invalid_empty_branch.txt", False),
    ],
)
def test_sample_programs(sample, accepted):
    if accepted:
        assert parse_file(sample) is not None
    else:
        with pytest.raises(ParseError):
            parse_file(sample)


def test_arithmetic_precedence_and_associativity():
    tree = parse_file("valid_assign_arithmetic.txt")
    expression = tree.children[0]
    assert expression.label == "op (+)"
    assert expression.children[1].label == "op (*)"

    left_associative = parse_file("valid_left_associative.txt").children[0]
    assert left_associative.label == "op (-)"
    assert left_associative.children[0].label == "op (-)"
