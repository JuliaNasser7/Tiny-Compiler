"""Custom exceptions.  Owner: Member 3"""


class TokenFormatError(Exception):
    """A line in the token input is malformed (bad format or unknown type)."""


class ParseError(Exception):
    """The token list does not follow the TINY grammar."""

    def __init__(self, message, token_index=None):
        super().__init__(message)
        self.token_index = token_index
