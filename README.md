# asciimath2mathml

Convert AsciiMath strings to Presentation MathML markup with 100% specification coverage.

## Overview

`asciimath2mathml` is a zero-dependency, high-performance Python library that compiles [AsciiMath](https://asciimath.org/) mathematical notation into semantically accurate Presentation MathML. It is designed as a direct peer to `latex2mathml`, providing fast, stateless in-memory conversion in standard Python (3.9+) and browser-based WebAssembly contexts via Pyodide.

## Features

- **Full AsciiMath Coverage** — 100% coverage of official AsciiMath symbols, operators, Greek letters, variants, matrices, delimiters, and structural constructs.
- **Zero Runtime Dependencies** — Pure Python standard library plus Lark parser.
- **High Performance & Built-in LRU Cache** — Cold parsing executes in sub-millisecond time; cached conversions (`@lru_cache`) resolve in sub-microsecond time.
- **Stateless Functional API** — Single `convert()` entrypoint, no stateful classes or setup required.
- **WebAssembly & Pyodide Compatible** — Pure Python architecture runs natively in-browser without compiled extensions.
- **Defensive Fallback Protocol** — Gracefully wraps unparseable expressions into `<mtext>` elements rather than crashing.
- **Formal EBNF Grammar** — Lark-based Earley parser resolving operator precedence and structural ambiguities.
- **Full TeX Alias Support** — Standard unescaped TeX command names (`times`, `div`, `infty`, `partial`, `implies`, `iff`, `subset`, etc.) work natively.

## Installation

```bash
pip install asciimath2mathml
```

Or for local development:

```bash
pip install -e ".[dev]"
```

## Usage

```python
from asciimath2mathml import convert

# Standard inline formula
result = convert("x^2 + y^2 = z^2")
# <math xmlns="http://www.w3.org"><mrow><msup><mi>x</mi><mn>2</mn></msup><mo>+</mo><msup><mi>y</mi><mn>2</mn></msup><mo>=</mo><msup><mi>z</mi><mn>2</mn></msup></mrow></math>

# Block display mode (centered, displaystyle)
result = convert("sum_(i=1)^n i^2", display_block=True)
# <math xmlns="http://www.w3.org"><mstyle displaystyle="true"><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msup><mi>i</mi><mn>2</mn></msup></mstyle></math>
```

### Inspecting and Managing the LRU Cache

```python
# View cache statistics
print(convert.cache_info())
# CacheInfo(hits=..., misses=..., maxsize=512, currsize=...)

# Clear cached entries
convert.cache_clear()
```

## Syntax & Feature Highlights

### 1. Relational, Binary & Circled Operators
- **Relational**: `=`, `!=` / `ne` (≠), `<`, `>` / `lt`, `gt`, `<=`, `>=` / `le`, `ge`, `<<`, `>>` / `mlt`, `mgt` (≪, ≫), `-<` (≺), `>-` (≻), `-<=` (⪯), `>-=` (⪰), `~~` (≈), `~=` (≅), `-=` (≡), `prop` (∝)
- **Binary / Arithmetic**: `+`, `-`, `*`, `**` (∗), `***` (⋆), `xx` / `times` (×), `-:` / `div` (÷), `+-` / `pm` (±), `-+` (∓), `cdot` (⋅), `@` (∘), `><` (⋄)
- **Circled**: `o+` (⊕), `ox` (⊗), `o.` (⊙)

### 2. Logic & Set Theory
- **Logic**: `and` / `^^` (∧), `or` / `vv` (∨), `not` / `neg` (¬), `AA` / `forall` (∀), `EE` / `exists` (∃), `!EE` (∄), `TT` (⊤), `_|_` (⊥), `:.` / `therefore` (∴), `:'` / `because` (∵), `|--` (⊢), `|==` (⊨), `=>` / `implies` (⇒), `<=>` / `iff` (⇔)
- **Set Theory**: `in` (∈), `!in` / `notin` (∉), `ni` (∋), `sub` / `subset` (⊂), `sup` / `supset` (⊃), `sube` / `subseteq` (⊆), `supe` / `supseteq` (⊇), `nn` / `cap` (∩), `uu` / `cup` (∪), `\\` (∖), `emptyset` / `O/` (∅)

### 3. Number Sets, Constants & Greek
- **Blackboard Bold Sets**: `CC` (ℂ), `NN` (ℕ), `QQ` (ℚ), `RR` (ℝ), `ZZ` (ℤ)
- **Constants & Shapes**: `oo` / `infty` (∞), `del` / `partial` (∂), `grad` / `nabla` (∇), `aleph` (ℵ), `diamond` (◇), `square` (□), `/_` (∠), `/_\\` (△), `frown` (⌢)
- **Ellipses**: `cdots` (⋯), `vdots` (⋮), `ddots` (⋱)
- **Greek Letters**: All lowercase (`alpha` .. `omega`), uppercase (`Gamma`, `Delta`, `Theta`, `Lambda`, `Xi`, `Pi`, `Sigma`, `Phi`, `Psi`, `Omega`), and variants: `varepsilon` (ɛ), `vartheta` (ϑ), `varphi` (ϕ)

### 4. Arrows & Semidirect Products
- **Arrows**: `->` / `rarr` (→), `<-` / `larr` (←), `<->` / `harr` (↔), `>->` (↣), `->>` (↠), `>->>` (⤖), `|->` (↦), `uarr` (↑), `darr` (↓), `=>` / `rArr` / `Rightarrow` (⇒), `lArr` / `Leftarrow` (⇐), `<=>` / `hArr` / `Leftrightarrow` (⇔), `uArr` / `Uparrow` (⇑), `dArr` / `Downarrow` (⇓)
- **Semidirect Products**: `|><` (⋉), `><|` (⋊), `|><|` (⋈)

### 5. N-ary Big Operators with Limits
Operators automatically render limits above and below using `<munderover>` or `<munder>`:
- `sum_(i=1)^n` (∑), `prod_(i=1)^n` (∏)
- `int_a^b` (∫), `oint_C` (∮), `iint_D` (∬), `iiint_V` (∭)
- `lim_(x->0)` (lim)
- `nnn_(i=1)^k` / `bigcap` (⋂), `uuu_(i=1)^k` / `bigcup` (⋃)
- `^^^` / `bigwedge` (⋀), `vvv` / `bigvee` (⋁)

### 6. Matrices & Tables
- **Bracketed**: `[[a, b], [c, d]]` → `<mrow><mo>[</mo><mtable>…</mtable><mo>]</mo></mrow>`
- **Parenthesized**: `((a, b), (c, d))` → `<mrow><mo>(</mo><mtable>…</mtable><mo>)</mo></mrow>`
- **Braced**: `{{a, b}, {c, d}}` → `<mrow><mo>{</mo><mtable>…</mtable><mo>}</mo></mrow>`
- **Determinant**: `|(a, b), (c, d)|` or `|[a, b], [c, d]|` → `<mrow><mo>|</mo><mtable>…</mtable><mo>|</mo></mrow>`

### 7. Delimiters, Fences & Accents
- **Fences**: `(...)`, `[...]`, `{...}`, angle brackets `(:x:)` (⟨x⟩), invisible fence `{:x:}`
- **Fenced Functions**: `|x|` or `abs(x)` (|x|), `||x||` or `norm(x)` (∥x∥), `|__x__|` or `floor(x)` (⌊x⌋), `|~x~|` or `ceil(x)` (⌈x⌉)
- **Accents**: `hat x` (x̂), `bar x` (x̄), `tilde x` (x̃), `dot x` (ẋ), `ddot x` (ẍ), `vec x` (x⃗), `ul x` (x̱)
- **Derivatives**: `f'`, `f''`, `f'''` (f′, f″, f‴)

### 8. Text & Font Styles
- `text(word)` or `"word"` → `<mtext>word</mtext>`
- `bb(x)` → `<mstyle mathvariant="bold"><mi>x</mi></mstyle>`
- `bbb(x)` → `<mstyle mathvariant="double-struck"><mi>x</mi></mstyle>`
- `rm(x)` → `<mstyle mathvariant="normal"><mi>x</mi></mstyle>`
- `sf(x)` → `<mstyle mathvariant="sans-serif"><mi>x</mi></mstyle>`
- `cc(x)` → `<mstyle mathvariant="script"><mi>x</mi></mstyle>`
- `fr(x)` → `<mstyle mathvariant="fraktur"><mi>x</mi></mstyle>`
- `tt(x)` → `<mstyle mathvariant="monospace"><mi>x</mi></mstyle>`

### 9. Higher-Order Structural Constructs
- **Vertical Stacking**: `overset(top)(base)` → `<mover><base><top></mover>`, `underset(bottom)(base)` → `<munder><base><bottom></munder>`
- **Horizontal Braces & Arcs**:
  - `ubrace(x + y)` or `underbrace(x + y)` → `<munder><mrow>…</mrow><mo>⏟</mo></munder>`
  - `obrace(x + y)` or `overbrace(x + y)` → `<mover><mrow>…</mrow><mo>⏞</mo></mover>`
  - `overarc(AB)` → `<mover><mrow>…</mrow><mo>⌒</mo></mover>`
- **Cancellation**: `cancel(x)` → `<menclose notation="updiagonalstrike"><mi>x</mi></menclose>`
- **Coloring**: `color(red)(a/b)` → `<mstyle mathcolor="red"><mfrac>…</mfrac></mstyle>`

For complete mappings and comparative LaTeX tables, see [`COVERAGE_CHECKLIST.md`](./COVERAGE_CHECKLIST.md).

## API Reference

### `convert(asciimath_string: str, display_block: bool = False) -> str`

Compiles an AsciiMath string into a valid XHTML Presentation MathML string.

**Parameters:**
- `asciimath_string` (`str`): Raw AsciiMath formula notation.
- `display_block` (`bool`, default `False`): If `True`, wraps the output in `<mstyle displaystyle="true">` for centered, block-level presentation.

**Returns:**
- `str`: Serialized XML string with `xmlns="http://www.w3.org"` namespace declaration.

## Development

```bash
# Set up virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install package in editable mode with development dependencies
pip install -e ".[dev]"
```

## Testing

```bash
# Run full unit and regression test suite
pytest -v

# Run performance benchmarks
pytest tests/performance/ -v
```

## Performance

`asciimath2mathml` guarantees linear $O(N)$ execution scaling and sub-2.5ms compilation time for complex formulas on standard hardware. With the built-in LRU cache, repeated queries execute in sub-microsecond time.

## License

MIT
