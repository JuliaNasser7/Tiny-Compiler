# Team Guide

## Deliverables (from the project spec)

1. Working GUI application as an **exe**
2. Screenshots of examples run on the GUI
3. One document on LMS (uploaded by one member) listing all group member names

## Rules from the spec

- Token types must keep the **exact spelling** of the spec table (`IDENTIFIER`, `LESSTHAN`, `CLOSEDBRACKET`, ...).
- Output must say whether the program is **accepted or rejected**.
- Output must draw the syntax tree in a GUI.
- Error handling is required (no file chosen, invalid file, bad input).

## Shared interfaces (do not change without telling everyone)

```python
# tiny_parser/token_reader.py
Token(value, type)            # type is uppercase, e.g. "IDENTIFIER"

# tiny_parser/syntax_tree.py
Node(label, shape, children, sibling)
#   label    "read (x)", "assign (fact)", "if", "repeat", "write",
#            "op (<)", "id (x)", "const (0)"
#   shape    "rect" (statement) or "oval" (expression)
#   children list of Nodes drawn BELOW the parent
#   sibling  next statement, drawn to the RIGHT (linked by a horizontal line)
iter_nodes(root)              # yields every node in the tree
tree_to_text(root)            # indented text version of the tree

# gui/tree_layout.py   (Member 1 writes, Member 2 uses)
compute_layout(root) -> dict  # {node: (x, y)} center of each node, no overlaps
drawing_size(positions)       # (width, height) for the canvas scrollregion

# gui/tree_view.py     (Member 2 writes, Member 4 uses)
TreeView(master).draw(root)   # draws the tree on a canvas
```

Tree shape per construct:

| Construct | Children |
|-----------|----------|
| `assign (x)` | `[exp]` |
| `write` | `[exp]` |
| `if` | `[test, then_part]` or `[test, then_part, else_part]` |
| `repeat` | `[body, test]` |
| `op (+)` | `[left, right]` |

`then_part`, `else_part` and `body` are the **first statement** of a sequence; the rest follow through `.sibling`.

---

## Already done

| File | Notes |
|------|-------|
| `scanner/scanner.py` | Phase 1, complete |
| `tiny_parser/errors.py` | `TokenFormatError`, `ParseError` |
| `tiny_parser/token_reader.py` | Reads `value, TYPE` lines, case-insensitive |
| `tiny_parser/parser.py` | Complete recursive descent parser |
| `tiny_parser/syntax_tree.py` | `Node`, `iter_nodes`, `tree_to_text`, `save_tree_text` |
| `gui/main_window.py` | First version: load file, parse, accepted/rejected label |
| `main.py` | Launches the window |
| `docs/grammar_ebnf.md` | Full BNF -> EBNF document |
| `README.md` | Project overview |

## Still missing

| # | Item | File | Owner |
|---|------|------|-------|
| 1 | Tree layout: `compute_layout`, `drawing_size` | `gui/tree_layout.py` | Member 1 |
| 2 | Reader fixes reported by testing | `tiny_parser/token_reader.py` | Member 1 |
| 3 | Optional scan function (raw code -> tokens) | `tiny_parser/scan_helper.py` | Member 1 |
| 4 | Tree drawing: shapes, lines, scrollbars | `gui/tree_view.py` | Member 2 |
| 5 | GUI polish, error cases, resizable window | `gui/main_window.py` | Member 3 |
| 6 | Save-tree button | `gui/main_window.py` | Member 3 |
| 7 | Optional "Scan source code" button | `gui/main_window.py` | Member 3 |
| 8 | **All tests**, samples | `tests/` | Member 3 |

**Tests belong only to Member 3.** If anyone finds a bug, they fix it in their own files and ask Member 3 to add a test.

---

## Member 1: Tree layout & input

**Files:** `gui/tree_layout.py`, `tiny_parser/token_reader.py` (fixes only)

- [ ] Implement `compute_layout(root)` in `gui/tree_layout.py`. Instructions are inside the file.
  - Compute each subtree's width recursively, center the children under their parent, then place the sibling after the full width of the current subtree.
- [ ] Implement `drawing_size(positions)`.
- [ ] Compare the layout for the factorial program with Fig. 3.9 in the spec.
- [ ] Try large and deeply nested programs to check nothing overlaps.
- [ ] Fix any input problem Member 3 reports in `token_reader.py`. Keep error messages clear, with line numbers.
- [ ] Optional: create `tiny_parser/scan_helper.py` with `scan_to_token_text(source) -> str` that runs `Scanner` and returns the lines in `value, TYPE` format (`from scanner.scanner import Scanner, format_token`). Member 4 hooks it to a button.

**Done when:** `compute_layout(root)` gives non-overlapping positions for every sample.
**Push it early (by 6/12)** because Member 2 needs it.

## Member 2: Tree drawing

**Files:** `gui/tree_view.py`

- [ ] Implement `TreeView.draw(root)`. Instructions are inside the file.
  - **rectangle** for `shape == "rect"`, **oval** for `"oval"`, label centered inside
  - solid line from parent to each child
  - horizontal line between siblings
- [ ] Add horizontal and vertical scrollbars, and set the canvas `scrollregion` so big trees scroll.
- [ ] Until Member 1 pushes `compute_layout`, use fake positions to start.
- [ ] Make labels readable (font size) and make rectangles/ovals wide enough for long labels like `assign (fact)`.
- [ ] Make sure `draw()` can be called many times (clear the old tree first).
- [ ] Compare the drawn factorial tree with Fig. 3.9.

**Done when:** the drawn factorial tree matches Fig. 3.9 and large trees scroll without cutting anything off.

## Member 3: Tests, review & GUI
**Files:** `tests/` (everything), `docs/screenshots/`, `gui/main_window.py`, `main.py`

- [ ] Read `parser.py` next to `docs/grammar_ebnf.md` and check they match. Be ready to explain it to the TA.
- [ ] Add at least 10 samples in `tests/samples/` (list in `tests/samples/README.md`).
- [ ] Add a test for each sample in `tests/test_parser.py`.
- [ ] Report any bug to the file's owner (reader and layout: Member 1; drawing: Member 2; main window: fix it yourself).
- [ ] After the others merge: run **every** sample in the GUI.

**Done when:** `pytest` passes, the exe runs on a clean machine, and the LMS document is submitted. 

- [ ] Run the app and check every button: Load File, Parse, Clear.
- [ ] Handle: cancel in the file dialog, missing file, non-text file, empty textbox.
- [ ] Add a **Save tree as text** button using `save_tree_text` from `syntax_tree.py` (ask where to save with `filedialog.asksaveasfilename`).
- [ ] Show the failing token in the error message (`ParseError.token_index` gives its position in the token list).
- [ ] Make the window resizable and the layout clean.
- [ ] Once Member 2's `draw()` works, remove the text-popup fallback in `run_parse`, or keep it as a "Show as text" button.
- [ ] Optional: a "Scan source code" button using Member 1's `scan_to_token_text`.

**Done when:** every bad input gives a clear message and the app never crashes.

## Git rules

```bash
git checkout -b feature/<your-part>     # once
git add . && git commit -m "short message"
git pull origin main                     # before pushing, to catch conflicts early
git push origin feature/<your-part>      # then open a pull request
```

- Commit small and often, with clear messages.
- Another member reviews your pull request before it is merged.
- If you must change `Token` or `Node`, tell the whole team first.
- Only Member 3 builds the final exe, from an up-to-date `main`.
