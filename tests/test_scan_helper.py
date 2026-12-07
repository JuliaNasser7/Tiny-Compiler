"""Tests for converting TINY source into formatted token text."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from tiny_parser.scan_helper import scan_to_token_text


def test_scan_to_token_text_formats_each_token_on_its_own_line():
    assert scan_to_token_text("read x; write 42") == (
        "read, read\n"
        "x, Identifier\n"
        ";, semicolon\n"
        "write, write\n"
        "42, number"
    )


def test_scan_to_token_text_ignores_comments():
    assert scan_to_token_text("{ comment } write x") == (
        "write, write\n"
        "x, Identifier"
    )


def test_scan_to_token_text_returns_empty_string_for_empty_source():
    assert scan_to_token_text("") == ""


def test_scan_to_token_text_includes_scanner_error_tokens():
    assert scan_to_token_text("@") == "@, error"
