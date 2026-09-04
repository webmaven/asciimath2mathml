# Changelog

All notable changes to this project will be documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [Unreleased]

## [0.2.0] — 2026-09-03

### Fixed

- **`<<` / `>>`** — much-less-than and much-greater-than were previously tokenised
  as two separate `<` / `>` characters. They are now correctly recognised as single
  operators and mapped to `≪` / `≫`.
- **`-+`** (minus-plus `∓`) — the operator was present in the symbol map but absent
  from the grammar, so it was never matched as a single token. Now correctly parsed
  and mapped to `∓`.
- **Angle-bracket delimiters `(:...:)`** — the grammar already accepted `(:` / `:)`
  as bracket types, but the transformer always rendered them as `(` / `)` because it
  read Token types rather than the transformed bracket strings. Now correctly rendered
  as `⟨` / `⟩`.
- **Font-style operators `bb`, `cc`, `tt`, `fr`** — previously emitted a non-semantic
  `<mrow><mo>bb</mo>...</mrow>` wrapper. Now correctly emit
  `<mstyle mathvariant="bold|script|monospace|fraktur">` as per MathML 3.0.

### Added

- **`cdot`** — centered dot operator, maps to `⋅` (`<mo>⋅</mo>`).
- **`uarr`** — up arrow, maps to `↑`.
- **`darr`** — down arrow, maps to `↓`.
- **`!EE`** — "there does not exist" quantifier, maps to `∄`.
- **`\\`** (two backslashes) — set-difference operator, maps to `∖`.
- **`rm(...)`** — roman / upright text style via
  `<mstyle mathvariant="normal">`.
- **`sf(...)`** — sans-serif text style via
  `<mstyle mathvariant="sans-serif">`.
- **`{:...:}` invisible fences** — grouping brackets that produce no visible
  glyph (the inner expression is wrapped in `<mrow>` with no `<mo>` elements).
- **GitHub Actions CI** (`.github/workflows/ci.yml`) — runs unit and performance
  tests across Python 3.9–3.12 on every push and pull request.
- **`CONTRIBUTING.md`** — documents virtual-environment setup, the test commands,
  and the red-green TDD cycle used for new features.
- **Matrix variants**:
  - `pmatrix` — `((a,b),(c,d))` → `<mo>(</mo><mtable>…</mtable><mo>)</mo>`.
  - `Bmatrix` — `{{a,b},{c,d}}` → `<mo>{</mo><mtable>…</mtable><mo>}</mo>`.
  - `vmatrix` — `|(a,b),(c,d)|` or `|[a,b],[c,d]|` → `<mo>|</mo><mtable>…</mtable><mo>|</mo>`.
- **Floor / ceiling brackets**:
  - `|__…__|` → `<mo>⌊</mo>…<mo>⌋</mo>`.
  - `|~…~|` → `<mo>⌈</mo>…<mo>⌉</mo>`.
- **Absolute value** — `|x|` and functional `abs(x)` both render
  `<mrow><mo>|</mo>…<mo>|</mo></mrow>`.
- **Norm** — `||x||` and functional `norm(x)` both render
  `<mrow><mo>∥</mo>…<mo>∥</mo></mrow>`.
- **Double-arrow aliases** (all produce `<mo>` elements):
  - `lArr` / `Leftarrow` → `⇐`
  - `rArr` / `Rightarrow` → `⇒`
  - `uArr` / `Uparrow` → `⇑`
  - `dArr` / `Downarrow` → `⇓`
  - `hArr` / `Leftrightarrow` → `⇔`
- **Multiple integrals**:
  - `iint` → `<mo>∬</mo>` with `<munderover>` limits when used as `iint_a^b`.
  - `iiint` → `<mo>∭</mo>` with `<munderover>` limits when used as `iiint_a^b`.
- **LRU result cache** — `convert()` is now decorated with
  `@lru_cache(maxsize=512)`.  Cache hits return in sub-microsecond time
  (100,000–500,000× faster than cold parses).  Callers can inspect the cache
  via `convert.cache_info()` and flush it with `convert.cache_clear()`.

---

## [0.1.0] — 2026-09-03

### Added

- Initial release.
- Lark Earley parser with a formal EBNF grammar (`grammar.lark`).
- Stateless `convert(asciimath_string, display_block=False) -> str` public API.
- Graceful-degradation fallback: malformed input is wrapped in `<mtext>` rather
  than raising an exception.
- **Core elements**: identifiers (`<mi>`), numbers (`<mn>`), operators (`<mo>`),
  quoted text (`<mtext>`).
- **Scripts**: `msub`, `msup`, `msubsup` for `_`, `^`, and combined `_^`.
- **Fractions**: `/` operator and explicit `frac` binary operator → `<mfrac>`.
- **Roots**: `sqrt` → `<msqrt>`, `root` → `<mroot>`.
- **Large operators**: `sum`, `prod`, `int`, `oint`, `lim` with `<munderover>` /
  `<munder>` limit placement.
- **Trigonometric functions**: `sin`, `cos`, `tan`, `cot`, `sec`, `csc`,
  `arcsin`, `arccos`, `arctan`.
- **Hyperbolic functions**: `sinh`, `cosh`, `tanh`, `coth`.
- **Logarithms**: `log`, `ln`, `exp`.
- **Matrices**: `[[a,b],[c,d]]` syntax → `<mtable>/<mtr>/<mtd>`.
- **Greek letters**: full lower- and uppercase set.
- **Special symbols**: `oo` (∞), `xx` (×), `-:` (÷), `~~` (≈), `-=` (≡),
  `+-` (±), `><` (⋄), arrows (`->`, `=>`, `<-`, `|->`, `<->`, `<=>`).
- **Set theory**: `in`, `!in`/`notin`, `ni`, `sub`, `sup`, `sube`, `supe`,
  `nn`/`cap`, `uu`/`cup`, `emptyset`, `prop`.
- **Logic**: `and`, `or`, `not`, `AA`, `EE`, `:.`, `:'`.
- **Accents**: `hat`, `bar`, `vec`, `tilde`, `dot`, `ddot`, `ul`.
- **Prime notation**: `f'`, `f''`, `f'''` → `′`, `″`, `‴`.
- **Partial / nabla**: `del` (∂), `grad` (∇).
- **Grouping delimiters**: `(`, `[`, `{` with matching close brackets.
- **Absolute value**: `|...|`.
- **Inline vs block display**: `display_block=True` wraps output in
  `<mstyle displaystyle="true">`.
- **`stackrel`** binary operator.
- Performance benchmark suite (`tests/performance/`).
