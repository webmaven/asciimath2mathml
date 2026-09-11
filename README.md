# asciimath2mathml

Convert AsciiMath strings to Presentation MathML markup with 100% specification coverage.

## Overview

`asciimath2mathml` is a zero-dependency, high-performance Python library that compiles [AsciiMath](https://asciimath.org/) mathematical notation into semantically accurate Presentation MathML. It is designed as a direct peer to `latex2mathml`, providing fast, stateless in-memory conversion in standard Python (3.10+) and browser-based WebAssembly contexts via Pyodide.

## Features

- **Full AsciiMath Coverage** — 100% coverage of official AsciiMath symbols, operators, Greek letters, variants, matrices, delimiters, and structural constructs.
- **Zero Runtime Dependencies** — Pure Python standard library plus Lark parser.
- **High Performance & Built-in LRU Cache** — Cold parsing executes in sub-millisecond time; cached conversions (`@lru_cache`) resolve in sub-microsecond time.
- **Stateless Functional API** — String conversion (`convert()`) and direct ElementTree integration (`convert_to_element()`).
- **Strict Syntax Validation Mode** — Opt-in `strict=True` raises `AsciiMathSyntaxError` with line, column, token, and parser error diagnostics, alongside graceful `<mtext>` fallback by default.
- **Command-Line Interface (CLI)** — Terminal commands `asciimath2mathml` and `a2m`, and `python -m asciimath2mathml` module execution.
- **PEP 561 Typed** — Built-in `py.typed` marker with comprehensive type annotations for Mypy and IDE static analysis.
- **WebAssembly & Pyodide Compatible** — Pure Python architecture runs natively in-browser without compiled extensions.
- **Defensive Fallback Protocol** — Gracefully wraps unparseable expressions into `<mtext>` elements rather than crashing.
- **Formal EBNF Grammar** — Lark-based Earley parser resolving operator precedence and structural ambiguities.
- **Full TeX Alias Support** — Standard unescaped TeX command names (`times`, `div`, `infty`, `partial`, `implies`, `iff`, `subset`, etc.) work natively.
- **Jupyter & IPython Rich Display** — `convert()` returns a `MathMLResult` string subclass with `_repr_html_()` and `_repr_mimebundle_()` for zero-configuration automatic notebook rendering.
- **Property-Based Testing** — Hypothesis-powered property tests verifying parser robustness invariants across arbitrary Unicode strings.
- **Continuous Integration & Automated Releases** — Multi-Python CI matrix (Python 3.10–3.14), automated PyPI releases via Trusted Publishing (OIDC), and weekly Dependabot updates.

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
# <math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><msup><mi>x</mi><mn>2</mn></msup><mo>+</mo><msup><mi>y</mi><mn>2</mn></msup><mo>=</mo><msup><mi>z</mi><mn>2</mn></msup></mrow></math>

# Block display mode (centered, displaystyle)
result = convert("sum_(i=1)^n i^2", display="block")
# <math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle displaystyle="true"><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msup><mi>i</mi><mn>2</mn></msup></mstyle></math>
```

### Cache Control

By default, `convert()` memoizes conversions in an LRU cache with a capacity of 512 entries. You can inspect cache statistics, clear cached entries, or dynamically reconfigure cache capacity (including disabling caching or setting unbounded caching):

```python
from asciimath2mathml import clear_cache, configure_cache, convert, get_cache_info

# View cache statistics
print(get_cache_info())  # or convert.cache_info()
# CacheInfo(hits=..., misses=..., maxsize=512, currsize=...)

# Clear cached entries
clear_cache()  # or convert.cache_clear()

# Reconfigure cache capacity (e.g., 1024 entries, or None for unbounded)
configure_cache(maxsize=1024)

# Disable caching completely
configure_cache(maxsize=0)
```

### ElementTree API (`convert_to_element`)

To integrate directly with Python's standard `xml.etree.ElementTree` or manipulate the parsed DOM prior to serialization:

```python
import xml.etree.ElementTree as ET
from asciimath2mathml import convert_to_element

# Convert directly to an ElementTree Element
element = convert_to_element("sqrt(x^2 + 1)")
print(element.tag)  # math
print(element.attrib["xmlns"])  # http://www.w3.org/1998/Math/MathML

# Append to an existing XML/HTML document
body = ET.Element("body")
convert_to_element("sum_(i=1)^n i", parent=body, display="block")

# Pretty-print indented XML
indented = convert_to_element("x^2", indent=2)
print(ET.tostring(indented, encoding="unicode"))
```

### Strict Mode and Error Handling

By default, unparseable input is defensively wrapped in an `<mtext>` element rather than raising an exception. In validation workflows where syntax errors must be caught, pass `strict=True`. `AsciiMathSyntaxError` provides rich diagnostic attributes including `.line`, `.column`, `.token`, and `.details`:

```python
from asciimath2mathml import AsciiMathSyntaxError, convert_to_element

# Default defensive fallback
elem = convert_to_element("(")
# <math xmlns="http://www.w3.org/1998/Math/MathML"><mtext>(</mtext></math>

# Strict mode raises AsciiMathSyntaxError with position and token diagnostics
try:
    convert_to_element("x +\n)", strict=True)
except AsciiMathSyntaxError as err:
    print(f"Validation failed: {err}")
    # Output: Validation failed: Invalid AsciiMath syntax at line 2, col 1: 'x +\n)'
    print(f"Line: {err.line}")  # 2
    print(f"Column: {err.column}")  # 1
    print(f"Token: {err.token}")  # ')'
    print(f"Details: {err.details}")  # Parser error details
```

### Jupyter / IPython Integration

`convert()` returns a `MathMLResult` instance, a `str` subclass that implements `_repr_html_()` and `_repr_mimebundle_()`. In Jupyter and IPython notebooks, expressions returning `MathMLResult` render automatically as visual mathematics without extra display helpers:

```python
from asciimath2mathml import convert

# Directly renders formatted MathML in notebook cells:
result = convert("sum_(i=1)^n i^2 = (n(n+1)(2n+1))/6")

# Inspect rich display representations:
result._repr_html_()
# '<math xmlns="http://www.w3.org/1998/Math/MathML">...'

result._repr_mimebundle_()
# {'text/html': '<math ...>...', 'text/plain': '<math ...>...'}
```

Because `MathMLResult` inherits from `str`, standard string operations and assertions continue to work identically:

```python
res = convert("x^2")
assert isinstance(res, str)  # True
assert res.startswith("<math")  # True
```

## Command-Line Interface (CLI)

`asciimath2mathml` provides both `asciimath2mathml` and `a2m` terminal commands (as well as `python -m asciimath2mathml`):

```bash
# Convert a formula argument
asciimath2mathml "x^2 + y^2 = z^2"

# Block display mode
asciimath2mathml -b "sum_(i=1)^n i^2"

# Pretty-print output XML with indentation
asciimath2mathml -p "x^2"

# Read formula from an input file
asciimath2mathml -f formula.txt

# Read formula from stdin pipe
echo "sqrt(a^2 + b^2)" | asciimath2mathml

# Strict mode (fails with exit code 1 on syntax error)
asciimath2mathml -s "x^"

# Omit xmlns attribute from root <math> element
asciimath2mathml --no-xmlns "x^2"

# Write output to file
asciimath2mathml -o output.xml "x^2"
```

### CLI Options

```text
usage: asciimath2mathml [-h] [-f FILE] [-b] [-p] [-s] [--no-xmlns] [-o OUTPUT]
                        [-v]
                        [formula]

Convert AsciiMath strings to MathML markup.

positional arguments:
  formula              AsciiMath formula to convert.

options:
  -h, --help           show this help message and exit
  -f, --file FILE      Path to input file containing AsciiMath formula(s).
  -b, --block          Set display="block" (displaystyle="true").
  -p, --pretty         Pretty-print output XML with indentation.
  -s, --strict         Enable strict mode (fails on syntax errors).
  --no-xmlns           Omit xmlns attribute from output <math> element.
  -o, --output OUTPUT  Optional output file destination (writes to stdout if
                       omitted).
  -v, --version        show program's version number and exit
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

### `convert(asciimath_string: str, display: Literal["inline", "block"] = "inline") -> MathMLResult`

Compiles an AsciiMath string into valid XHTML Presentation MathML markup wrapped in a `MathMLResult`.

**Parameters:**
- `asciimath_string` (`str`): Raw AsciiMath formula notation.
- `display` (`Literal["inline", "block"]`, default `"inline"`): Display mode, `"inline"` or `"block"`. If `"block"`, wraps the output in `<mstyle displaystyle="true">` for centered, block-level presentation.

**Returns:**
- `MathMLResult`: String subclass (`str`) containing the serialized XML string with `xmlns="http://www.w3.org/1998/Math/MathML"` namespace declaration and rich Jupyter/IPython display hooks.

### `MathMLResult(str)`

A `str` subclass representing serialized MathML markup. Implements `_repr_html_()` and `_repr_mimebundle_()` for zero-configuration rich rendering in Jupyter and IPython notebook environments while retaining full string compatibility (`isinstance(result, str)` is `True`).

### `convert_to_element(asciimath_string: str, *, display: Literal["inline", "block"] = "inline", parent: ET.Element | None = None, strict: bool = False, indent: int | None = None, xmlns: str | None = "http://www.w3.org/1998/Math/MathML") -> ET.Element`

Compiles an AsciiMath string into an `xml.etree.ElementTree.Element` representing the root `<math>` node.

**Parameters:**
- `asciimath_string` (`str`): Raw text formula notation input string.
- `display` (`Literal["inline", "block"]`, default `"inline"`): Display mode, `"inline"` or `"block"`.
- `parent` (`ET.Element | None`, optional): Optional parent element to which the `<math>` element is appended.
- `strict` (`bool`, default `False`): If `True`, raises `AsciiMathSyntaxError` when input cannot be parsed instead of falling back to `<mtext>`.
- `indent` (`int | None`, optional): Optional indentation level in spaces for pretty-printing.
- `xmlns` (`str | None`, default `"http://www.w3.org/1998/Math/MathML"`): XML namespace for the `<math>` element, or `None`/`""` to omit.

**Returns:**
- `ET.Element`: The root `<math>` element with XML namespace declaration (if provided).

### `configure_cache(maxsize: int | None = 512) -> None`

Reconfigures the conversion LRU cache capacity. Pass an integer (e.g. `1024`) to set a new maximum size, `None` for unbounded caching, or `0` to disable caching completely.

### `clear_cache() -> None`

Flushes all cached formula entries from the conversion LRU cache. Also available as `convert.cache_clear()`.

### `get_cache_info() -> CacheInfo`

Returns a named tuple `CacheInfo(hits, misses, maxsize, currsize)` detailing conversion cache performance. Also available as `convert.cache_info()`.

### Exceptions

- `AsciiMathError`: Base exception class for all errors in the package.
- `AsciiMathSyntaxError`: Subclass of `AsciiMathError` raised by `convert_to_element(..., strict=True)` and CLI `-s`/`--strict` when syntax parsing fails. Exposes rich diagnostic attributes:
  - `line` (`int | None`): 1-indexed line number where the syntax failure occurred.
  - `column` (`int | None`): 1-indexed column position within the line where the failure occurred.
  - `details` (`str | None`): First line of the underlying parser error detail message.
  - `token` (`str | None`): Errant token string or character value, if identified.

### Type Hints & PEP 561

`asciimath2mathml` includes the `py.typed` marker file specified by PEP 561 and provides comprehensive type hints. Type checkers such as Mypy and Pyright will validate usage automatically without additional stub packages.

### Package Version

The package version is accessible programmatically via `asciimath2mathml.__version__`, dynamically resolved from installed package metadata via `importlib.metadata`:

```python
import asciimath2mathml

print(asciimath2mathml.__version__)
```

When running uninstalled from a source checkout without package metadata, it falls back to a development version identifier (such as `"0.2.0.dev0"`).

## Development

```bash
# Set up virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install package in editable mode with development dependencies
pip install -e ".[dev]"
```

## Testing & Quality Assurance

```bash
# Run full test suite with coverage
pytest tests/ -v --cov=asciimath2mathml

# Run property-based tests with Hypothesis
pytest tests/test_properties.py

# Run linter checks
ruff check .

# Check code formatting
ruff format --check .

# Run static type checker
mypy src/

# Run pre-commit hooks across all files
pre-commit run --all-files
```

Property-based testing is implemented using [Hypothesis](https://hypothesis.readthedocs.io/) (`tests/test_properties.py`) to verify parser robustness invariants:
- **Crash-free Unicode Parsing**: `convert()` with `strict=False` never raises exceptions on arbitrary Unicode strings.
- **XML Well-Formedness**: Output always parses as valid XML with `<math>` root.
- **Element Nesting Invariants**: Validates child count requirements for structural elements (e.g. `<mfrac>`, `<msub>`, `<msup>`, `<msubsup>`, `<mroot>`, `<mtable>`).
- **Strict Error Handling**: Unbalanced delimiters raise `AsciiMathSyntaxError` under `strict=True`.
- **Cache Idempotence & Consistency**: Cold parsing and cached hits produce identical outputs.

## CI/CD & Automated Releases

- **Multi-Python CI**: GitHub Actions test matrix runs unit tests, property tests, benchmarks, linting (`ruff`), and type checking (`mypy`) across Python 3.10 through 3.14 on every push and pull request.
- **Trusted Publishing (OIDC)**: Automated releases are published to PyPI via GitHub Actions upon pushing a version tag (`v*`) using PyPI's OpenID Connect Trusted Publishing (eliminating long-lived API tokens).
- **Dependabot**: Automated weekly updates monitor and create pull requests for both Python package dependencies (`pyproject.toml`) and GitHub Actions workflows (`.github/workflows/`).

## Performance

`asciimath2mathml` guarantees linear $O(N)$ execution scaling and sub-2.5ms compilation time for complex formulas on standard hardware. With the built-in LRU cache, repeated queries execute in sub-microsecond time.

## License

MIT
