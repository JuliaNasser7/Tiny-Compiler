# TINY Parser (Phase 2)

Recursive descent parser for the TINY language with a Tkinter GUI.
Input: list of `tokenvalue, TOKENTYPE`. Output: accepted/rejected + syntax tree.

## Run
    python main.py

## Test
    pytest

## Build exe
    pyinstaller --onefile --windowed main.py

## Structure
| Folder | Purpose |
|--------|---------|
| `scanner/` | Phase 1 scanner (unchanged) |
| `tiny_parser/` | Token reader, parser, syntax tree |
| `gui/` | Main window + tree drawing |
| `tests/` | Unit tests + sample token files |
| `docs/` | EBNF grammar, screenshots |

## Team
| Member | Owns |
|--------|------|
| 1 | `tiny_parser/parser.py` (statements) + `docs/grammar_ebnf.md` |
| 2 | `tiny_parser/parser.py` (expressions) + `tiny_parser/syntax_tree.py` |
| 3 | `tiny_parser/token_reader.py`, `tiny_parser/errors.py` |
| 4 | `main.py`, `gui/main_window.py` |
| 5 | `gui/tree_view.py`, `tests/`, exe build, screenshots |

## Git workflow
- `main` is stable only. Work on `feature/<name>` branches, merge via pull request.
- Shared interfaces: `Token(value, type)` and `Node(label, shape, children, sibling)`. Do not change without telling the team.
