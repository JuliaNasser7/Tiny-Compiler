# TINY Grammar (EBNF)

## 1. Original BNF

```
program       → stmt-sequence
stmt-sequence → stmt-sequence ; statement | statement
statement     → if-stmt | repeat-stmt | assign-stmt | read-stmt | write-stmt
if-stmt       → if exp then stmt-sequence end
              | if exp then stmt-sequence else stmt-sequence end
repeat-stmt   → repeat stmt-sequence until exp
assign-stmt   → identifier := exp
read-stmt     → read identifier
write-stmt    → write exp
exp           → simple-exp comparison-op simple-exp | simple-exp
comparison-op → < | =
simple-exp    → simple-exp addop term | term
addop         → + | -
term          → term mulop factor | factor
mulop         → * | /
factor        → ( exp ) | number | identifier
```
## 2. EBNF (used by the parser)

```
program       → stmt_sequence
stmt_sequence → statement { ";" statement }
statement     → if_stmt | repeat_stmt | assign_stmt | read_stmt | write_stmt
if_stmt       → "if" exp "then" stmt_sequence [ "else" stmt_sequence ] "end"
repeat_stmt   → "repeat" stmt_sequence "until" exp
assign_stmt   → IDENTIFIER ":=" exp
read_stmt     → "read" IDENTIFIER
write_stmt    → "write" exp
exp           → simple_exp [ comparison-op simple_exp ]
comparison-op → "<" | "="
simple_exp    → term { addop term }
addop         → "+" | "-"
term          → factor { mulop factor }
mulop         → "*" | "/"
factor        → NUMBER | IDENTIFIER | "(" exp ")"
```
Notation: `{ x }` = zero or more, `[ x ]` = optional, `|` = choice.

## 3. Conversion notes

| BNF problem | EBNF fix | Parser code |
|-------------|----------|-------------|
| Left recursion in `stmt-sequence` | `statement { ";" statement }` | `while` loop on `SEMICOLON` |
| Left recursion in `simple-exp` | `term { addop term }` | `while` loop on `PLUS`/`MINUS` |
| Left recursion in `term` | `factor { mulop factor }` | `while` loop on `MULT`/`DIV` |
| Two `if` rules with a common prefix | `[ "else" stmt_sequence ]` | `if current is ELSE:` |
| Two `exp` alternatives with a common prefix | `simple_exp [ comparison_op simple_exp ]` | `if current is LESSTHAN/EQUAL:` |

- **Associativity:** the loops build the tree left to right, so `a - b - c` becomes `(a - b) - c`.
- **Precedence (low → high):** comparison, `+ -`, `* /`, parentheses.
- **No dangling else:** `end` closes every `if`, so the grammar is unambiguous.

## 4. Terminals → token types

| Grammar | Token type | Grammar | Token type |
|---------|-----------|---------|-----------|
| `;` | SEMICOLON | `<` | LESSTHAN |
| `if` | IF | `=` | EQUAL |
| `then` | THEN | `+` | PLUS |
| `else` | ELSE | `-` | MINUS |
| `end` | END | `*` | MULT |
| `repeat` | REPEAT | `/` | DIV |
| `until` | UNTIL | `(` | OPENBRACKET |
| `read` | READ | `)` | CLOSEDBRACKET |
| `write` | WRITE | identifier | IDENTIFIER |
| `:=` | ASSIGN | number | NUMBER |

## 5. Parser decisions (one token of lookahead)

| Function | Chosen by current token |
|----------|------------------------|
| `statement` | IF → if_stmt, REPEAT → repeat_stmt, IDENTIFIER → assign_stmt, READ → read_stmt, WRITE → write_stmt, else error |
| `stmt_sequence` loop | continues while token is SEMICOLON |
| `if_stmt` | optional part when token is ELSE; must end with END |
| `exp` | optional part when token is LESSTHAN or EQUAL |
| `factor` | NUMBER, IDENTIFIER, or OPENBRACKET, else error |

A `stmt_sequence` ends at `end`, `else`, `until`, or end of input (these belong to the enclosing statement).

## 6. Syntax tree nodes

| Construct | Node label | Shape | Children |
|-----------|-----------|-------|----------|
| read | `read (x)` | rectangle | none |
| assign | `assign (x)` | rectangle | expression |
| write | `write` | rectangle | expression |
| if | `if` | rectangle | test, then-part, [else-part] |
| repeat | `repeat` | rectangle | body, test |
| operator | `op (<)` | oval | left, right |
| identifier | `id (x)` | oval | none |
| number | `const (0)` | oval | none |

Consecutive statements are linked as **siblings** (drawn side by side).

## 7. Note on the spec example

The sample token list in the project PDF is missing the `1,NUMBER` token after `fact := `, so it is invalid TINY and the parser rejects it. `tests/samples/factorial.txt` uses the corrected version (`fact := 1;`).