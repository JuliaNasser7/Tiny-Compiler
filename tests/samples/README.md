# Sample token files

Each file holds one token per line (`value,TYPE`). `tests/test_parser.py` runs every file below.

## Valid (must be ACCEPTED)

| File | Content | Status |
|------|---------|--------|
| `factorial.txt` | Example from the spec | done |
| `if_else.txt` | `if ... then ... else ... end` | done |
| `nested_if.txt` | `if` inside `if` | done |
| `nested_repeat.txt` | `repeat` inside `repeat` | done |
| `parentheses.txt` | `x := (1 + 2) * 3` | done |
| `single_statement.txt` | one `read` only | done |
| `all_operators.txt` | uses `+ - * / < =` | done |

## Invalid (must be REJECTED)

| File | Problem | Status |
|------|---------|--------|
| `invalid_missing_end.txt` | `if` without `end` | done |
| `invalid_missing_until.txt` | `repeat` without `until` | done |
| `invalid_missing_then.txt` | `if` without `then` | done |
| `invalid_assign_no_exp.txt` | `x := ;` (the spec PDF's own typo) | done |
| `invalid_trailing_semicolon.txt` | `;` before `end` | done |
| `invalid_unbalanced_bracket.txt` | `(1 + 2` | done |
| `invalid_bad_type.txt` | unknown token type (rejected by the token reader) | done |
