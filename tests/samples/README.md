# Parser samples

Each `.txt` file uses the scanner output format (`value, TYPE`) and has a matching case in `tests/test_parser.py`.

| Sample | Expected result | Coverage |
|---|---|---|
| `factorial.txt` | Accept | Nested `if`, arithmetic, repeat, and statement sequences |
| `valid_read_write.txt` | Accept | Read/write statements |
| `valid_assign_arithmetic.txt` | Accept | Assignment and arithmetic precedence |
| `valid_parentheses.txt` | Accept | Parenthesized expression |
| `valid_comparison.txt` | Accept | Less-than expression and `if` |
| `valid_if_else.txt` | Accept | Equality and optional `else` branch |
| `valid_repeat.txt` | Accept | Repeat body and until condition |
| `valid_nested_control.txt` | Accept | Nested `if` and `repeat` with `else` |
| `valid_statement_sequence.txt` | Accept | Multiple statements separated by semicolons |
| `valid_left_associative.txt` | Accept | Left-associative subtraction |
| `valid_all_arithmetic.txt` | Accept | Addition, subtraction, multiplication, and division |
| `invalid_missing_end.txt` | Reject | Missing `end` |
| `invalid_missing_operand.txt` | Reject | Missing expression operand |
| `invalid_missing_semicolon.txt` | Reject | Adjacent statements without a separator |
| `invalid_empty_branch.txt` | Reject | Empty `then` branch |
