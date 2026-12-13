"""Tests for tiny_parser/token_reader.py."""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from tiny_parser.errors import TokenFormatError
from tiny_parser.token_reader import read_tokens, read_tokens_from_file


def test_basic_line():
    tok = read_tokens("x, IDENTIFIER")[0]
    assert (tok.value, tok.type) == ("x", "IDENTIFIER")


def test_no_space_after_comma():
    assert read_tokens(";,SEMICOLON")[0].type == "SEMICOLON"


def test_lowercase_and_scanner_format():
    assert read_tokens("x, Identifier")[0].type == "IDENTIFIER"
    assert read_tokens(";, semicolon")[0].type == "SEMICOLON"


def test_blank_lines_ignored():
    assert len(read_tokens("\n\nx, IDENTIFIER\n\n;,SEMICOLON\n")) == 2


def test_windows_line_endings():
    assert len(read_tokens("x, IDENTIFIER\r\n;,SEMICOLON\r\n")) == 2


def test_unknown_type_rejected():
    with pytest.raises(TokenFormatError):
        read_tokens("x, BANANA")


def test_missing_comma_rejected():
    with pytest.raises(TokenFormatError):
        read_tokens("x IDENTIFIER")


def test_empty_input_rejected():
    with pytest.raises(TokenFormatError):
        read_tokens("")
    with pytest.raises(TokenFormatError):
        read_tokens("   \n  \n")


def test_no_file_selected():
    with pytest.raises(TokenFormatError):
        read_tokens_from_file("")


def test_missing_file():
    with pytest.raises(TokenFormatError):
        read_tokens_from_file("does_not_exist.txt")


def test_scanner_error_token_has_friendly_message():
    with pytest.raises(TokenFormatError, match="scanner error token"):
        read_tokens("@, error")


def test_error_message_includes_line_number():
    with pytest.raises(TokenFormatError, match="line 2"):
        read_tokens("x, IDENTIFIER\ny, BANANA")


def test_every_spec_token_type_accepted():
    types = ("SEMICOLON IF THEN ELSE END REPEAT UNTIL IDENTIFIER ASSIGN READ WRITE "
             "LESSTHAN EQUAL PLUS MINUS MULT DIV OPENBRACKET CLOSEDBRACKET NUMBER").split()
    assert [t.type for t in read_tokens("\n".join(f"v, {t}" for t in types))] == types
