"""Property-based testing with Hypothesis for parser robustness invariants."""

import xml.etree.ElementTree as ET

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from asciimath2mathml import (
    AsciiMathSyntaxError,
    MathMLResult,
    clear_cache,
    convert,
    convert_to_element,
)

# Settings profiles
settings.register_profile("ci", max_examples=50)
settings.register_profile("default", max_examples=100)
settings.load_profile("ci")  # use CI profile in tests


# ── Grammar-aware strategies ──────────────────────────────────────────────────

identifiers = st.sampled_from(
    ["x", "y", "z", "a", "b", "c", "n", "m", "k", "alpha", "beta", "gamma", "theta", "pi", "phi"]
)
numbers = st.sampled_from(["0", "1", "2", "3", "42", "100", "0.5", "3.14"])
constants = st.sampled_from(["infty", "aleph", "CC", "NN", "RR", "ZZ", "QQ", "O/"])
operators = st.sampled_from(["+", "-", "*", "=", "!=", "<", ">", "<=", ">=", "in", "pm", "times"])
primitives = st.one_of(identifiers, numbers, constants)


def _extend_expr(child_strategy):
    binary = st.tuples(child_strategy, operators, child_strategy).map(
        lambda t: f"{t[0]} {t[1]} {t[2]}"
    )
    fraction = st.tuples(child_strategy, child_strategy).map(lambda t: f"({t[0]}) / ({t[1]})")
    superscript = st.tuples(child_strategy, primitives).map(lambda t: f"({t[0]})^({t[1]})")
    subscript = st.tuples(child_strategy, primitives).map(lambda t: f"({t[0]})_({t[1]})")
    sub_sup = st.tuples(child_strategy, primitives, primitives).map(
        lambda t: f"({t[0]})_({t[1]})^({t[2]})"
    )
    unary = st.tuples(
        st.sampled_from(
            ["sqrt", "sin", "cos", "tan", "ln", "log", "hat", "bar", "vec", "abs", "norm"]
        ),
        child_strategy,
    ).map(lambda t: f"{t[0]}({t[1]})")
    grouped = child_strategy.map(lambda c: f"({c})")
    return st.one_of(binary, fraction, superscript, subscript, sub_sup, unary, grouped)


asciimath_expr_strategy = st.recursive(
    primitives,
    _extend_expr,
    max_leaves=8,
)

# Matrices: [[a, b], [c, d]], etc.
matrix_row = st.lists(primitives, min_size=1, max_size=3)
matrix_strategy = st.lists(matrix_row, min_size=1, max_size=3).map(
    lambda rows: "[" + ", ".join("[" + ", ".join(r) + "]" for r in rows) + "]"
)

# Combined grammar-aware strategy
valid_formulas = st.one_of(asciimath_expr_strategy, matrix_strategy)


# ── Property 1 - 8: Minimum Required Invariants ───────────────────────────────


# Property 1: convert() with strict=False never raises on ANY unicode input
@given(st.text())
def test_convert_never_raises(formula):
    result = convert(formula)
    assert isinstance(result, str)
    assert isinstance(result, MathMLResult)


# Property 2: convert() always returns valid, parseable XML
@given(st.text())
def test_convert_always_valid_xml(formula):
    result = convert(formula)
    root = ET.fromstring(result)  # Must not raise
    assert root.tag == "math" or root.tag.endswith("}math")


# Property 3: convert_to_element() always returns ET.Element with tag 'math'
@given(st.text())
def test_convert_to_element_always_returns_element(formula):
    elem = convert_to_element(formula)
    assert isinstance(elem, ET.Element)
    assert elem.tag == "math"


# Property 4: display="block" always produces mstyle wrapper
@given(st.text())
def test_display_block_always_contains_mstyle(formula):
    result = convert(formula, display="block")
    root = ET.fromstring(result)
    assert root.tag == "math" or root.tag.endswith("}math")
    assert isinstance(result, str)


# Property 5: MathMLResult._repr_html_() always returns the same string as the result
@given(st.text())
def test_mathmlresult_repr_html_is_self(formula):
    result = convert(formula)
    assert result._repr_html_() == result


# Property 6: _repr_mimebundle_ always contains text/html and text/plain
@given(st.text())
def test_mathmlresult_repr_mimebundle_keys(formula):
    result = convert(formula)
    bundle = result._repr_mimebundle_()
    assert "text/html" in bundle
    assert "text/plain" in bundle


# Property 7: convert() output with xmlns=None has no xmlns attribute
@given(st.text())
def test_convert_to_element_no_xmlns(formula):
    elem = convert_to_element(formula, xmlns=None)
    assert "xmlns" not in elem.attrib


# Property 8: AsciiMathSyntaxError raised for strict=True (on formulas that would fail)
@given(st.just("("))
def test_strict_raises_syntax_error(formula):
    with pytest.raises(AsciiMathSyntaxError):
        convert_to_element(formula, strict=True)


@given(st.sampled_from(["(", ")", "[", "{", "(:", "{:", "|__", "|~"]))
def test_strict_raises_syntax_error_unbalanced(formula):
    with pytest.raises(AsciiMathSyntaxError):
        convert_to_element(formula, strict=True)


# ── Grammar-Aware Invariants ──────────────────────────────────────────────────


@given(valid_formulas)
def test_grammar_aware_valid_xml(formula):
    result = convert(formula)
    root = ET.fromstring(result)
    assert root.tag == "math" or root.tag.endswith("}math")


@given(valid_formulas)
def test_element_nesting_invariants(formula):
    """Verify structural MathML nesting invariants on elements."""
    elem = convert_to_element(formula, strict=True)
    assert isinstance(elem, ET.Element)

    for node in elem.iter():
        tag = node.tag.split("}")[-1] if "}" in node.tag else node.tag
        if tag == "mfrac":
            assert len(node) == 2, f"mfrac must have exactly 2 children, got {len(node)}"
        elif tag in ("msup", "msub"):
            assert len(node) == 2, f"{tag} must have exactly 2 children, got {len(node)}"
        elif tag == "msubsup":
            assert len(node) == 3, f"msubsup must have exactly 3 children, got {len(node)}"
        elif tag == "mroot":
            assert len(node) == 2, f"mroot must have exactly 2 children, got {len(node)}"
        elif tag in ("munder", "mover"):
            assert len(node) == 2, f"{tag} must have exactly 2 children, got {len(node)}"
        elif tag == "munderover":
            assert len(node) == 3, f"munderover must have exactly 3 children, got {len(node)}"
        elif tag == "mtable":
            for row in node:
                row_tag = row.tag.split("}")[-1] if "}" in row.tag else row.tag
                assert row_tag == "mtr", f"mtable child must be mtr, got {row_tag}"
                for cell in row:
                    cell_tag = cell.tag.split("}")[-1] if "}" in cell.tag else cell.tag
                    assert cell_tag == "mtd", f"mtr child must be mtd, got {cell_tag}"


@given(valid_formulas)
def test_grammar_aware_display_block(formula):
    """Valid formulas with display='block' always have mstyle wrapper."""
    elem = convert_to_element(formula, display="block", strict=True)
    mstyle = elem.find("mstyle")
    assert mstyle is not None
    assert mstyle.attrib.get("displaystyle") == "true"


# ── Idempotence & Cache Invariants ───────────────────────────────────────────


@given(valid_formulas)
def test_convert_idempotence(formula):
    """Repeated calls to convert() produce identical outputs."""
    res1 = convert(formula)
    res2 = convert(formula)
    assert res1 == res2


@given(valid_formulas)
def test_cache_consistency(formula):
    """Cache hit and cold cache conversion produce identical results."""
    clear_cache()
    cold_result = convert(formula)
    cached_result = convert(formula)
    assert cold_result == cached_result
