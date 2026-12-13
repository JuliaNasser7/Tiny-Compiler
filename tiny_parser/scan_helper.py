from scanner.scanner import Scanner, TokenType, format_token


def scan_to_token_text(source: str) -> str:
    """
    A helper that tokenizes a code into a formatted string
    of tokens; one formatted token per line
    """
    scanner = Scanner(source)
    tokens = scanner.tokenize()

    formatted_token_list = []
    for token in tokens:
        formatted_token = format_token(token)
        formatted_token_list.append(formatted_token)

    formatted_tokens_string = "\n".join(formatted_token_list)
    return formatted_tokens_string


def scan_source(source: str):
    """Scan TINY source code for the GUI.

    Returns (token_text, errors):
      token_text  one "value, type" line per valid token (error tokens left out)
      errors      list of (line, message) for every lexical error found
    """
    scanner = Scanner(source)
    tokens = scanner.tokenize()
    lines = [format_token(t) for t in tokens if t.type != TokenType.ERROR]
    return "\n".join(lines), list(scanner.errors)
