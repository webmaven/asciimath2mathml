# Contributing to asciimath2mathml

## Development setup

```bash
git clone https://github.com/<owner>/asciimath2mathml.git
cd asciimath2mathml
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

> **Note:** the package must be installed in editable mode (`pip install -e .`)
> before running tests. Without it, `import asciimath2mathml` will fail with a
> `ModuleNotFoundError`.

## Running tests

```bash
# Unit tests (~0.5 s)
pytest tests/ --ignore=tests/performance -v

# Performance benchmarks
pytest tests/performance/ -v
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
    ├── __init__.py       # Public API — exposes convert()
    ├── core.py           # Parser init, convert(), defensive fallback
    ├── grammar.lark      # Lark EBNF grammar (Earley parser)
    └── transformer.py    # Lark Transformer → xml.etree.ElementTree
tests/
├── unit/test_assertions.py    # Structural XML assertion tests
├── performance/test_benchmark.py
├── test_accents.py
├── test_partial_nabla.py
├── test_prime.py
└── test_set_theory.py
```

## Code conventions

- **Zero new runtime dependencies.** Only `lark` is allowed at runtime.
- All public functions must have docstrings.
- Transformer methods must remain stateless.
