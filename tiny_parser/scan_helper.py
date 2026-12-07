from scanner.scanner import Scanner, format_token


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
