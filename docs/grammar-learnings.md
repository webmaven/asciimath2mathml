# AsciiMath2MathML Grammar & Parser Learnings

Read this document on demand when editing `src/asciimath2mathml/grammar.lark`, `src/asciimath2mathml/transformer.py`, or `src/asciimath2mathml/core.py`.

* **Standing Instruction**: When you solve a grammar problem, do not leave `grammar.lark` as the only record—append an explanation as prose here, including what you tried that *didn't* work and why.

## Recorded Grammar Learnings

### 1. Binary `frac_expr` (`/`) vs. Literal Slash `//` (`cff3584`)
- **Problem**: The original `expr: inter_expr+ (DIV inter_expr)*` rule could not parse expressions with tokens after `/` (`1/2 + 3/4`, `sin(x)/x = 1`), dropped all intermediate terms before a trailing `/` (`int_0^oo e^(-x^2) dx = sqrt(pi)/2` collapsed to `frac(int_0^oo, 2)`), conflated `/` (`<mfrac>`) with `//` (`<mo>/</mo>`), and failed on signed or constant denominators (`a / -b`, `1 / oo`, `E / hbar`).
- **What Didn't Work**:
  - Patching `expr()` in `transformer.py` without changing `grammar.lark` could not recover operator precedence between `/` and surrounding additive/relational tokens.
- **Solution**:
  - Replaced flat `(DIV inter_expr)*` with explicit left-associative `frac_expr` (`/` -> `<mfrac>`) distinct from `SLASH_OP: "//"` (`<mo>/</mo>`), allowing unary-signed denominators (`a / -b`) and `SYMBOL_CONST` denominators (`1 / oo`, `E / hbar`).

### 2. Alphanumeric `SYMBOL_CONST.2` Prefix Collision (`oo`, `TT`) (`cff3584`)
- **Problem**: Placing `"oo"` (`∞`) and `"TT"` (`⊤`) at terminal priority `.2` outside a negative alphanumeric lookahead caused the lexer to split ordinary identifiers like `oox` (`oo` + `x`) and `TTable` (`TT` + `able`).
- **What Didn't Work**:
  - Raising `IDENTIFIER` rule/terminal priority did not help because `SYMBOL_CONST.2` outranked `IDENTIFIER` at the lexer stage before Earley built any parse tree.
- **Solution**:
  - Moved `oo|TT` inside the `(?![A-Za-z0-9])`-guarded regex group of `SYMBOL_CONST.2` so alphabetic constants only match on word boundaries.

### 3. Splitting `FUNC_OP.2` from Paren-Stripping `UNARY_OP` & Under/Over Scripts (`cff3584`)
- **Problem**: Treating standard functions (`sin`, `cos`, `det`, `gcd`, `lcm`, `min`, `max`, `inf`, `lub`, `glb`) as `UNARY_OP` broke `sin^2(x)`, `log_2(x)`, standalone `sin`, and improperly stripped parentheses from function calls, while `ubrace(...)_(...)` / `obrace(...)^(...)` emitted `<msub>`/`<msup>` instead of `<munder>`/`<mover>`.
- **What Didn't Work**:
  - Adding `sin`, `det`, etc. to `UNARY_OP` stripped `(x)` (`sin(x)` -> `sin x`) and prevented scripts from attaching directly to the function operator (`sin^2(x)`).
- **Solution**:
  - Separated `FUNC_OP.2` (functions that preserve arguments and accept scripts or stand alone as `<mo>`) from layout `UNARY_OP` (`sqrt`, `hat`, `vec`, `bar`, `ubrace`, `obrace`, etc., which strip outer grouping `(...)`/`{...}` per `asciimath.org`).
  - Added `_underover_elems` routing `min`, `max`, `inf`, `lub`, `glb`, `ubrace`/`underbrace`, and `obrace`/`overbrace` scripts to `<munder>` / `<mover>` / `<munderover>`.

### 4. Generalized `fenced_matrix` vs. Nested Grouping Parens `((a+b))` (`cff3584`)
- **Problem**: Hardcoding separate matrix rules per bracket pair failed on asymmetric piecewise functions (`{ (1, x>=0), (0, x<0) :}`), while allowing 1-row 1-column matrices misparsed nested grouping parens `((a+b))` as a 1×1 matrix.
- **Solution**:
  - Generalized `fenced_matrix` across `left_bracket ... right_bracket` requiring either `>= 2` rows or a 1-row multi-column row (`[[a, b]]`), so piecewise `{ ... :}` renders as a matrix while `((a+b))` stays nested grouping parens.

### 5. `TEXT` Single-Pass Unescaping, Outer Space `<mspace>` & `IDENTIFIER` Lookahead Sync (`1a19ce6`, `cff3584`)
- **Problem**:
  1. `TEXT` literals left raw `\"`/`\\` escape backslashes, and browser MathML engines collapse leading/trailing spaces inside `<mtext>if </mtext>` (rendering `"if " x > 0` as `ifx > 0`).
  2. `IDENTIFIER`'s negative lookahead in `grammar.lark` could silently drift from the transformer's symbol tables whenever new keywords/Greek letters were added.
- **Solution**:
  1. Single-pass regex unescaping for `\"` and `\\` in `TEXT`, plus wrapping leading/trailing spaces in `<mspace width="1ex" />` (`_build_text_element`) matching `asciimath.org`.
  2. Enforced exact synchronization between `grammar.lark` terminals/lookaheads and `transformer.py` symbol maps via `tests/test_grammar_sync.py`.
