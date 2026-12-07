# Scanner Helper

`tiny_parser/scan_helper.py` provides `scan_to_token_text(source)`, a small
adapter between raw TINY source code and the project's formatted token text.
It uses `Scanner` to tokenize the source and `format_token` to format each
token.

## Function interface

```python
scan_to_token_text(source: str) -> str
```

- **Input:** raw TINY source code as a string.
- **Output:** a string containing one formatted token per line, in the form
  `value, TYPE`.

For example:

```python
scan_to_token_text("read x; write 42")
```

returns:

```text
read, read
x, Identifier
;, semicolon
write, write
42, number
```

Token type spelling and capitalization come from `scanner.scanner.format_token`.
The token reader accepts these type names case-insensitively, so scanner output
such as `Identifier` and `semicolon` can be passed to `read_tokens`.

## Behavior and edge cases

- Tokens are returned in source order, separated by newline characters. There
  is no extra trailing newline.
- Comments are skipped by the scanner and therefore do not appear in the
  returned text.
- Empty source, or source containing only comments and whitespace, produces an
  empty string. The separate `read_tokens` function rejects empty input.
- The scanner represents illegal characters and other lexical problems as
  `ERROR` tokens. The helper formats those tokens too; for example, `@` becomes
  `@, error`. Since `ERROR` is not an accepted token-reader type, callers
  should account for scanner errors before passing the text to `read_tokens`.

The helper itself does not parse the resulting tokens or change scanner error
handling; it only converts the scanner's token list into formatted text.

## Tests

Run the focused tests from the project root with:

```powershell
python -m pytest tests/test_scan_helper.py
```

`tests/test_scan_helper.py` checks the multiline output for ordinary tokens,
comment omission, empty-source output, and formatting of an error token.
