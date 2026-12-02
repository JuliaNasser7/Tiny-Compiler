# tiny-compiler-frontend

A two-phase compiler front end for the **TINY** language, built for the Compilers course (Ain Shams University).

| Phase | What it does | Where |
|-------|--------------|-------|
| 1. Scanner | Turns TINY source code into a list of `value, TYPE` tokens | `scanner/` |
| 2. Parser | Checks the tokens against the TINY grammar and draws the syntax tree in a GUI | `tiny_parser/`, `gui/` |

```
source code ──► scanner ──► tokens (value, TYPE) ──► parser ──► Accepted/Rejected + syntax tree
```

## Requirements

- Python 3.9+ (Tkinter is included with the standard installer)
- `pip install -r requirements.txt` (pytest, pyinstaller)

## Phase 1: Scanner

DFA-based scanner (`scanner/scanner.py`). Handles identifiers, numbers, reserved words, `:=`, special symbols and `{ comments }`. Illegal characters, a lone `:` and unterminated comments are reported as lexical errors.

```bash
python scanner/scanner.py input.tiny tokens.txt
```

Output format (one token per line):

```
read, read
x, Identifier
;, semicolon
```

## Phase 2: Parser

Recursive descent parser built from the EBNF grammar in [`docs/grammar_ebnf.md`](docs/grammar_ebnf.md).

```bash
python main.py
```

1. Paste tokens into the textbox, or click **Load File**.
2. Click **Parse**.
3. The window shows **Accepted** or **Rejected: reason**, and draws the syntax tree if accepted.

### Input format

One token per line: `tokenvalue, TOKENTYPE`. The type is case-insensitive, so the scanner's output can be pasted directly.

```
read,READ
x, IDENTIFIER
;,SEMICOLON
```

### Token types

`SEMICOLON IF THEN ELSE END REPEAT UNTIL IDENTIFIER ASSIGN READ WRITE LESSTHAN EQUAL PLUS MINUS MULT DIV OPENBRACKET CLOSEDBRACKET NUMBER`

### Syntax tree

- Statements are **rectangles**, expressions are **ovals**.
- Sub-nodes go below their parent; the next statement in a sequence goes to the right.

### Error handling

| Case | Result |
|------|--------|
| No file chosen / file cannot be opened | Warning message |
| Empty input | Rejected: input is empty |
| Malformed line or unknown token type | Rejected: line number and reason |
| Grammar violation (e.g. missing `end`) | Rejected: expected X, found Y |

## Run the tests

```bash
pytest
```

## Build the executable

```bash
pyinstaller --onefile --windowed main.py
```

The exe is created in `dist/`.

## Project structure

```
tiny-compiler-frontend/
├── main.py                    # GUI entry point
├── scanner/
│   └── scanner.py             # Phase 1
├── tiny_parser/
│   ├── token_reader.py        # "value, TYPE" lines -> Token list
│   ├── parser.py              # recursive descent parser
│   ├── syntax_tree.py         # Node class + text output
│   └── errors.py              # TokenFormatError, ParseError
├── gui/
│   ├── main_window.py         # main window
│   ├── tree_layout.py         # computes node positions
│   └── tree_view.py           # draws the tree on a canvas
├── tests/
│   ├── test_parser.py
│   └── samples/               # example token files
└── docs/
    ├── grammar_ebnf.md        # BNF -> EBNF
    ├── TEAM_GUIDE.md          # tasks per member
    └── screenshots/
```

## Git workflow

- `main` always works. Never commit directly to it.
- One branch per member: `feature/<name>`. Merge through a pull request reviewed by one other member.
- Shared interfaces (`Token`, `Node`) must not change without telling the team. See [`docs/TEAM_GUIDE.md`](docs/TEAM_GUIDE.md).
