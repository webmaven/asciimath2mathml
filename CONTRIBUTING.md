# Contributing to asciimath2mathml

## Development setup

`asciimath2mathml` requires **Python 3.11+**.

```bash
git clone https://github.com/webmaven/asciimath2mathml.git
cd asciimath2mathml
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]" --group docs
```

> **Note:** the package must be installed in editable mode (`pip install -e .`)
> before running tests. Without it, `import asciimath2mathml` will fail with a
> `ModuleNotFoundError`.

## Running tests & quality checks

```bash
# Unit tests with coverage (enforces fail_under = 90)
pytest tests/ --ignore=tests/performance -v --cov=asciimath2mathml

# Performance benchmarks
pytest tests/performance/ -v

# Linting, formatting, and strict type checking
ruff check src/ tests/
ruff format --check src/ tests/
mypy src/

# Build documentation portal with Golem
golem build
```

On Windows, run the bundled verification wrapper:

```powershell
.\bin\verify.ps1
```

## Adding a new feature

This project follows the red-green TDD cycle. The complete symbol inventory is
in [`SYMBOL_REFERENCE.md`](./SYMBOL_REFERENCE.md):

1. Pick a feature marked `❌` in the checklist.
2. Write a failing test asserting the expected MathML output.
3. Extend [`grammar.lark`](./src/asciimath2mathml/grammar.lark) if a new token is
   needed.
4. Update [`transformer.py`](./src/asciimath2mathml/transformer.py) to emit the
   correct `xml.etree.ElementTree` nodes.
5. Confirm all tests pass: `pytest tests/ --ignore=tests/performance -v`
6. Mark the feature `✅` in `SYMBOL_REFERENCE.md`.
7. Commit with a descriptive message (e.g. `feat: add floor/ceiling bracket support`).

## Project layout

```
src/
└── asciimath2mathml/
    ├── __init__.py       # Public API exports
    ├── __main__.py       # python -m asciimath2mathml entrypoint
    ├── cli.py            # CLI (asciimath2mathml / a2m)
    ├── core.py           # Parser init, convert(), convert_to_element(), cache control
    ├── exceptions.py     # AsciiMathError, AsciiMathSyntaxError
    ├── grammar.lark      # Lark EBNF grammar (Earley parser)
    ├── py.typed          # PEP 561 type checking marker
    └── transformer.py    # Lark Transformer → xml.etree.ElementTree
docs/
├── index.adoc            # Documentation home & quick start
├── syntax-reference.adoc # Complete AsciiMath → MathML syntax & symbol reference
├── contributing.adoc     # Contributor guide
├── changelog.adoc        # Release history
└── license.adoc          # MIT License & ecosystem licensing note
tests/
├── performance/test_benchmark.py
├── test_accents_styles_layout.py
├── test_cli.py
├── test_core_api.py
├── test_delimiters_and_matrices.py
├── test_fractions_roots_scripts.py
├── test_functions_and_bigops.py
├── test_grammar_sync.py
├── test_greek_and_constants.py
├── test_operators_and_relations.py
└── test_properties.py
```

## Code conventions

- **Zero new runtime dependencies.** Only `lark` is allowed at runtime.
- All public functions must have docstrings.
- Transformer methods must remain stateless.
