# Changelog

All notable changes to this project will be documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## Unreleased

### Changed

- **Acyclic PEP 735 `docs` Dependency Group (Task 8.38):** Moved `docs = ["golem-docs>=0.2.0a1"]` from published `[project.optional-dependencies]` into PEP 735 `[dependency-groups]` in `pyproject.toml`, and updated `.github/workflows/deploy-docs.yml`, `README.md`, `CONTRIBUTING.md`, and `docs/contributing.adoc` to install via `pip install -e . --group docs` / `pip install -e ".[dev]" --group docs`.
- **PEP 639 License Metadata & Module Export Hygiene:** Migrated `pyproject.toml` from table `license = {text = "MIT"}` to PEP 639 SPDX expression `license = "MIT"` and declared explicit `__all__` in `__main__.py`.
- **Unified `convert()` API, Thread-Safe Bounded LRU Cache & Strict Input Validation:** Expanded `convert(asciimath_string, *, display="inline", strict=False, indent=None, xmlns=MATHML_NS)` with keyword-only options matching `convert_to_element()` (minus `parent`), exported `MATHML_NS`, and routed `cli.py` directly through `convert()`. Replaced the monkey-patched `convert.cache_clear`/`convert.cache_info` attributes and `ConvertCallable` protocol (`# type: ignore`) with a thread-safe `OrderedDict` LRU cache returning a `CacheInfo` `NamedTuple` managed via `clear_cache()`, `get_cache_info()`, and `configure_cache()`. Invalid `display`, negative/boolean `indent`, and negative/boolean `maxsize` now raise `ValueError`. Declared explicit `__all__` across all public submodules and tightened `IDENTIFIER` lookahead sync checks to exact bidirectional equality.
- **AsciiMath Grouping-Bracket Stripping & Function Precedence:** Outer grouping `(...)` / `{...}` delimiters are now stripped on fraction operands (`(a+b)/(c+d)`), scripts (`sum_(i=1)^n`), and unary/binary layout arguments (`sqrt(x)`, `bb(R)`, `overset(a)(b)`), while double parens (`((a+b))`) preserve inner fences instead of misparsing as 1×1 matrices. Standard mathematical functions (`sin`, `cos`, ..., `log`, `ln`, `exp`, `det`, `dim`, `mod`, `gcd`, `lcm`, `sech`, `csch`, `arcsec`, `arccsc`, `arccot`) now preserve argument parentheses (`sin(x)`), support scripts (`sin^2(x)`, `log_2(x)`), and parse standalone as `<mo>`, while `min`, `max`, `inf`, `lub`, and `glb` support `<munder>`/`<munderover>` limits.
- **Documentation Portal (Golem Migration):** Added Golem documentation configuration (`[tool.golem]` in `pyproject.toml`), `docs/` portal (`syntax-reference.adoc`, `contributing.adoc`, `changelog.adoc`, `license.adoc`), GitHub Pages deployment workflow (`.github/workflows/deploy-docs.yml`), and adopted the shared **Malachite** green/gold theme (`themes/malachite/`).
- **Strict Typing & Coverage Gates:** Enabled `strict = true` under `[tool.mypy]` in `pyproject.toml`, added full static type annotations to `MathMLTransformer` in `src/asciimath2mathml/transformer.py`, and configured `[tool.coverage]` with `fail_under = 90`.
- **Tooling Python Target Alignment:** Set Ruff `target-version = "py311"` and Mypy `python_version = "3.11"` in `pyproject.toml` to match `requires-python = ">=3.11"`.

### Fixed

- **Multi-Term Fractions, Constant Denominators, `//` Escape, `root`, `stackrel`, `TEXT` Escapes/Spacing & Thread-Safe Init:** Restructured `/` division as a left-associative binary fraction rule supporting leading/trailing terms (`1/2 + 3/4`, `a + b / c`), equations, constant-symbol denominators (`1 / oo`, `E / hbar`), and signed denominators (`a / -b`) without dropping intermediate operands; separated `//` to emit inline `<mo>/</mo>`; fixed `root(n)(x)` `<mroot>` child order (`<mroot>x, n</mroot>`) and `stackrel` (`<mover>`); added single-pass `\"` and `\\` unescaping plus `<mspace width="1ex" />` padding for leading/trailing spaces in `TEXT` literals (`"if " x > 0`); and guarded lazy `_get_parser()` initialization with `threading.Lock`.
- **Greek Letters, Standard Symbols, Punctuation & Piecewise Matrices:** Mapped all 33 standard Greek letters (`alpha`–`omega`, `Gamma`–`Omega`) to Unicode glyphs in `_SPECIAL_IDENT_MAP`; added `,`, `;`, `!`, `%`, `:.` (`∴`), `:'` (`∵`), `quad`/`qquad` (`<mspace>`), `o-`/`ominus`, `dag`, `ddag`, `hbar`, and primes on groups/subscripts (`(x+y)'`, `x_0'`); and generalized fenced matrices across asymmetric delimiters so piecewise cases (`{(1, x>=0), (0, x<0):}`) emit `<mtable>`.
- **Block MathML `display="block"` Attribute:** `convert_to_element()` now emits `display="block"` directly on the root `<math>` element whenever `display="block"` is requested (including on the non-strict `<mtext>` fallback element), matching HTML5 / MathML Core block-centering semantics without downstream XML string patching.

## [0.3.0b2] - 2026-12-17

### Fixed

- Narrowed `convert_to_element()` exception handling from `except (ParseError, Exception)` to `except UnexpectedInput` so internal non-parse exceptions propagate instead of being swallowed or mislabeled as `AsciiMathSyntaxError` (`#5`).
- Unified large-operator subscript handling (`_UNDER_OPS`) across `sub` and `sub_sup` so `sum_i`, `prod_i`, `int_0`, `oint_C`, `iint_D`, and `iiint_V` consistently emit `<munder>` (`#5`).
- Fixed `text(...)` unary transformation to construct a fresh `<mtext>` element instead of mutating compound child element tags in place (`#5`).
- Deduplicated `matrix` / `matrix_rows` / `matrix_row` onto `_build_matrix` and `_build_matrix_row` (`#5`).

### Changed

- Replaced private `functools._CacheInfo` import with a public `CacheInfo` `Protocol` (`#5`).
- Raised minimum supported Python version to `>=3.11` (dropping EOL Python 3.10) (`#5`).
- Enforced Unix LF line endings across tracked files and added `bin/verify.ps1` contributor verification wrapper.

## [0.3.0b1] - 2026-09-11

### Changed

- **Display Mode Parameter (`display`)**: Replaced legacy boolean `display_block` with `display: Literal["inline", "block"] = "inline"` across `convert()` and `convert_to_element()` for consistency and clarity.
- **`COVERAGE_CHECKLIST.md` renamed to `SYMBOL_REFERENCE.md`**: Now a complete symbol reference mapping AsciiMath inputs to LaTeX aliases and Presentation MathML output; updated all cross-references in `README.md`, `ROADMAP.md`, and `CONTRIBUTING.md`.
- **Default MathML Namespace (`xmlns`)**: Changed default namespace on the root `<math>` element to the full W3C MathML namespace `http://www.w3.org/1998/Math/MathML` (previously `http://www.w3.org`).
- **Build System**: Migrated packaging and build backend from legacy setuptools to Hatchling (`hatchling.build`).
- **Development Tooling & CI Matrix**:
  - Replaced legacy linters with Ruff (`ruff` linter and code formatter).
  - Added static type checking with Mypy (`mypy`).
  - Added `.pre-commit-config.yaml` git hook configuration.
  - Expanded GitHub Actions CI test matrix across Python 3.10 through 3.14.
- **Dynamic Package Version (`__version__`)**: `__version__` now resolved dynamically via `importlib.metadata` (with fallback to `"0.3.0b1.dev0"` when uninstalled).

### Added

- **Automated PyPI Release Workflow**: Automated PyPI release workflow using Trusted Publishing (OIDC) on tag pushes (`v*`).
- **Dependabot Configuration**: Dependabot configuration for automated dependency and GitHub Actions updates.
- **Property-Based Testing**: Property-based testing with Hypothesis (`tests/test_properties.py`) verifying parser robustness across arbitrary Unicode strings, valid XML serialization, and MathML element nesting invariants.
- **`MathMLResult` Rich Display Hook**: Added `MathMLResult` `str` subclass with `_repr_html_()` and `_repr_mimebundle_()` for Jupyter/IPython rich rendering, returned directly by `convert()`.
- **Dynamic Cache Control**: Added `configure_cache()`, `clear_cache()`, and `get_cache_info()` (alongside `convert.cache_clear()` and `convert.cache_info()`) for dynamic cache capacity configuration, flushing, and statistics inspection.
- **`convert_to_element()` API**: Programmatic entrypoint returning an `xml.etree.ElementTree.Element` `<math>` node for direct XML/HTML DOM manipulation and tree attachment.
- **Strict Parsing Mode & Rich Error Diagnostics**:
  - Added `strict=True` option to `convert_to_element()` and CLI `-s`/`--strict`.
  - Added `AsciiMathError` base exception and `AsciiMathSyntaxError` with `.line`, `.column`, `.details`, and `.token` attributes raised upon encountering invalid AsciiMath notation when strict mode is active.
- **Pretty-Printing (`indent`)**: Added `indent: int` parameter to `convert_to_element()` and `-p`/`--pretty` flag to the CLI for indented XML output.
- **Command-Line Interface (CLI)**: Added `asciimath2mathml` and short alias `a2m` console scripts, as well as `python -m asciimath2mathml` entrypoint, supporting positional formula arguments, file input (`-f`), piped stdin, block display (`-b`), indentation (`-p`), strict checking (`-s`), `--no-xmlns`, and file output (`-o`).
- **Type Checking Marker (PEP 561)**: Added `py.typed` marker file and comprehensive type hints for static analysis with Mypy and IDE autocompletion.
- **Tier 1.1 Relational and Binary Operators**:
  - Approximation and order relations: `-<` (`≺`), `>-` (`≻`), `-<=` (`⪯`), `>-=` (`⪰`), `~=` (`≅`).
  - Double inequalities: `mlt` (`≪`), `mgt` (`≫`).
  - Circled operators: `o+` (`⊕`), `ox` (`⊗`), `o.` (`⊙`).
  - Function composition: `@` (`∘`).
  - Lattice and logic constants: `^^` (`∧`), `vv` (`∨`), `_|_` (`⊥`), `TT` (`⊤`).
  - Star operator variants: `**` (`∗`), `***` (`⋆`).
- **Tier 1.2 & 1.3 Sets, Constants, Ellipses & Greek Variants**:
  - Blackboard bold number sets: `CC` (`ℂ`), `NN` (`ℕ`), `QQ` (`ℚ`), `RR` (`ℝ`), `ZZ` (`ℤ`).
  - Ellipses: `cdots` (`⋯`), `vdots` (`⋮`), `ddots` (`⋱`).
  - Mathematical constants and shapes: `aleph` (`ℵ`), `diamond` (`◇`), `square` (`□`), `O/` (`∅`).
  - Greek letter variants: `varepsilon` (`ɛ`), `vartheta` (`ϑ`), `varphi` (`ϕ`).
- **Tier 1.4 Standard TeX Command Aliases**:
  - Unescaped TeX operator aliases: `times` (`×`), `div` (`÷`), `pm` (`±`), `ne` (`≠`), `le` (`≤`), `ge` (`≥`), `lt` (`<`), `gt` (`>`), `infty` (`∞`), `partial` (`∂`), `nabla` (`∇`), `forall` (`∀`), `exists` (`∃`), `neg` (`¬`), `implies` (`⇒`), `iff` (`⇔`), `therefore` (`∴`), `because` (`∵`), `subset` (`⊂`), `supset` (`⊃`), `subseteq` (`⊆`), `supseteq` (`⊇`).
- **Tier 2 Arrows, Turnstiles, Semidirect Products & Geometry**:
  - Lowercase arrow aliases: `rarr` (`→`), `larr` (`←`), `harr` (`↔`).
  - Tail and double-headed arrows: `>->` (`↣`), `->>` (`↠`), `>->>` (`⤖`).
  - Turnstiles: `|--` (`⊢`), `|==` (`⊨`).
  - Semidirect products and bowtie: `|><` (`⋉`), `><|` (`⋊`), `|><|` (`⋈`).
  - Geometry symbols: `/_` (`∠`), `/_\\` (`△`), `frown` (`⌢`).
- **Tier 3 Functional Forms & N-ary Big Operators**:
  - Functional brackets: `floor(...)` (`⌊...⌋`), `ceil(...)` (`⌈...⌉`).
  - Blackboard bold font style: `bbb(...)` (`<mstyle mathvariant="double-struck">`).
  - N-ary big operators: `nnn` / `bigcap` (`⋂`), `uuu` / `bigcup` (`⋃`), `^^^` / `bigwedge` (`⋀`), `vvv` / `bigvee` (`⋁`).
  - Limit bound placement on big operators: automatically renders under/over via `<munder>` and `<munderover>`.
- **Tier 4 Higher-Order Structural Constructs**:
  - Vertical stacking: `overset(top)(base)` (`<mover><base><top></mover>`) and `underset(bottom)(base)` (`<munder><base><bottom></munder>`).
  - Horizontal braces and arcs: `ubrace(...)` / `underbrace(...)` (`<munder><expr><mo>⏟</mo></munder>`), `obrace(...)` / `overbrace(...)` (`<mover><expr><mo>⏞</mo></mover>`), `overarc(...)` (`<mover><expr><mo>⌒</mo></mover>`).
  - Strikeout / cancellation: `cancel(...)` (`<menclose notation="updiagonalstrike"><expr></menclose>`).
  - Color styling: `color(name)(expr)` (`<mstyle mathcolor="name"><expr></mstyle>`).
- **Test Suite Modernization**:
  - Upgraded all test suites across the repository to assert strict normalized XML equality (`normalize_xml(result) == normalize_xml(expected)`).

### Fixed

- **Fallback Double-Escaping Bug**: Eliminated double-escaping in defensive `<mtext>` fallback rendering where XML characters were encoded twice.
- **`!=` operator** — correctly maps to `<mo>≠</mo>` rather than literal `!=`.
- **Lexer identifier lookahead boundary** — synchronized negative lookahead `(?!(?:...)\b)` with all new operators and keywords to prevent greedy partial matches while preserving valid identifiers.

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
  tests across Python 3.9–3.14 on every push and pull request.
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
