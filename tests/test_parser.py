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
