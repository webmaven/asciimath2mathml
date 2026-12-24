"""Tests for atoms, fractions, roots, scripts, prime derivatives, and quoted text."""

from __future__ import annotations

import xml.etree.ElementTree as ET

import pytest

from asciimath2mathml import convert, convert_to_element


def normalize_xml(xml_str: str) -> str:
    """Round-trip through ElementTree to normalize XML string comparisons."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


# ── Basic atoms & scripts ────────────────────────────────────────────────────


def test_simple_identifier_and_number() -> None:
    assert normalize_xml(convert("x")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>x</mi></math>'
    )
    assert normalize_xml(convert("42")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mn>42</mn></math>'
    )
    assert normalize_xml(convert("x + 42")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>+</mo><mn>42</mn></mrow></math>'
    )


def test_scripts_sub_sup_and_subsup() -> None:
    assert normalize_xml(convert("x_1")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msub><mi>x</mi><mn>1</mn></msub></math>'
    )
    assert normalize_xml(convert("x^2")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msup><mi>x</mi><mn>2</mn></msup></math>'
    )
    assert normalize_xml(convert("x_1^2")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msubsup><mi>x</mi><mn>1</mn><mn>2</mn></msubsup></math>'
    )


# ── Fractions (`/` vs `//`, `frac`, signed denominators, paren stripping) ───


def test_simple_and_grouped_fractions() -> None:
    assert normalize_xml(convert("a / b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mfrac><mi>a</mi><mi>b</mi></mfrac></math>'
    )
    assert normalize_xml(convert("(a + b) / c")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mi>c</mi></mfrac>"
        "</math>"
    )
    assert normalize_xml(convert("frac(a)(b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mfrac><mi>a</mi><mi>b</mi></mfrac></math>'
    )


def test_sum_of_fractions() -> None:
    assert normalize_xml(convert("1/2 + 3/4")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mfrac><mn>1</mn><mn>2</mn></mfrac><mo>+</mo><mfrac><mn>3</mn><mn>4</mn></mfrac></mrow>"
        "</math>"
    )


def test_leading_and_trailing_terms_around_fraction() -> None:
    assert normalize_xml(convert("a + b / c")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mi>a</mi><mo>+</mo><mfrac><mi>b</mi><mi>c</mi></mfrac></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("a / b + c")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mfrac><mi>a</mi><mi>b</mi></mfrac><mo>+</mo><mi>c</mi></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("a + b / c + d")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mi>a</mi><mo>+</mo><mfrac><mi>b</mi><mi>c</mi></mfrac><mo>+</mo><mi>d</mi></mrow>"
        "</math>"
    )


def test_chained_division_left_associative() -> None:
    assert normalize_xml(convert("a / b / c")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac><mfrac><mi>a</mi><mi>b</mi></mfrac><mi>c</mi></mfrac>"
        "</math>"
    )


def test_continued_fraction_preserves_leading_terms() -> None:
    assert normalize_xml(convert("1 / (1 + 1 / (1 + x))")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac><mn>1</mn><mrow><mn>1</mn><mo>+</mo>"
        "<mfrac><mn>1</mn><mrow><mn>1</mn><mo>+</mo><mi>x</mi></mrow></mfrac>"
        "</mrow></mfrac>"
        "</math>"
    )


def test_equation_with_trailing_fraction_preserves_middle_terms() -> None:
    res = convert("int_0^oo e^(-x^2) dx = sqrt(pi)/2")
    assert "<munderover><mo>∫</mo><mn>0</mn><mo>∞</mo></munderover>" in res
    assert "<mo>=</mo>" in res
    assert "<mfrac><msqrt><mi>π</mi></msqrt><mn>2</mn></mfrac>" in res


def test_signed_numerators_and_denominators() -> None:
    assert normalize_xml(convert("-a / b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>-</mo><mfrac><mi>a</mi><mi>b</mi></mfrac></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("a / -b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac><mi>a</mi><mrow><mo>-</mo><mi>b</mi></mrow></mfrac>"
        "</math>"
    )
    assert normalize_xml(convert("a / -2")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac><mi>a</mi><mn>-2</mn></mfrac>"
        "</math>"
    )


def test_double_slash_emits_inline_slash_operator() -> None:
    assert normalize_xml(convert("a // b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mi>a</mi><mo>/</mo><mi>b</mi></mrow>"
        "</math>"
    )


def test_paren_and_brace_stripping_on_fractions_and_double_paren_retention() -> None:
    assert normalize_xml(convert("(a + b) / (c + d)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow>"
        "<mrow><mi>c</mi><mo>+</mo><mi>d</mi></mrow></mfrac>"
        "</math>"
    )
    assert normalize_xml(convert("((a + b)) / ((c + d))")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac>"
        "<mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow>"
        "<mrow><mo>(</mo><mrow><mi>c</mi><mo>+</mo><mi>d</mi></mrow><mo>)</mo></mrow>"
        "</mfrac>"
        "</math>"
    )
    assert normalize_xml(convert("{a + b} / c")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mi>c</mi></mfrac>"
        "</math>"
    )


# ── Radicals (`sqrt` & `root`) ───────────────────────────────────────────────


def test_square_root_and_nth_root() -> None:
    assert normalize_xml(convert("sqrt(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msqrt><mi>x</mi></msqrt></math>'
    )
    assert normalize_xml(convert("root(3)(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mroot><mi>x</mi><mn>3</mn></mroot>"
        "</math>"
    )
    assert normalize_xml(convert("root(n)(a + b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mroot><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mi>n</mi></mroot>"
        "</math>"
    )


# ── Prime derivatives ────────────────────────────────────────────────────────


def test_prime_single_double_triple_and_subscript() -> None:
    assert normalize_xml(convert("f'")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msup><mi>f</mi><mo>′</mo></msup></math>'
    )
    assert normalize_xml(convert("f''")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msup><mi>f</mi><mo>″</mo></msup></math>'
    )
    assert normalize_xml(convert("f'''")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msup><mi>f</mi><mo>‴</mo></msup></math>'
    )
    assert normalize_xml(convert("f'_n")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msub><msup><mi>f</mi><mo>′</mo></msup><mi>n</mi></msub></math>'
    )


def test_primes_on_groups_and_after_subscripts() -> None:
    assert normalize_xml(convert("(x + y)'")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<msup><mrow><mo>(</mo><mrow><mi>x</mi><mo>+</mo><mi>y</mi></mrow><mo>)</mo></mrow><mo>′</mo></msup>"
        "</math>"
    )
    assert normalize_xml(convert("x_0'")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<msubsup><mi>x</mi><mn>0</mn><mo>′</mo></msubsup>"
        "</math>"
    )


# ── Quoted text literals & single-pass unescaping ────────────────────────────


@pytest.mark.parametrize(
    ("expr", "expected_text"),
    [
        (r'"hello \"world\""', 'hello "world"'),
        (r'"a\\b"', r"a\b"),
        (r'"\\\""', r"\""),
        ('""', ""),
    ],
)
def test_text_literal_single_pass_unescaping(expr: str, expected_text: str) -> None:
    elem = convert_to_element(expr, strict=True)
    mtext = elem.find("mtext")
    assert mtext is not None
    assert (mtext.text or "") == expected_text


@pytest.mark.parametrize(
    ("expr", "expected_inner"),
    [
        (
            '"if " x > 0',
            '<mrow><mrow><mtext>if</mtext><mspace width="1ex" /></mrow><mi>x</mi><mo>&gt;</mo><mn>0</mn></mrow>',
        ),
        (
            'x > 0 " and " y > 0',
            '<mrow><mi>x</mi><mo>&gt;</mo><mn>0</mn><mrow><mspace width="1ex" /><mtext>and</mtext><mspace width="1ex" /></mrow><mi>y</mi><mo>&gt;</mo><mn>0</mn></mrow>',
        ),
        (
            '" then"',
            '<mrow><mspace width="1ex" /><mtext>then</mtext></mrow>',
        ),
        (
            '" "',
            '<mspace width="1ex" />',
        ),
        (
            'text("if ")',
            '<mrow><mtext>if</mtext><mspace width="1ex" /></mrow>',
        ),
        (
            '"hello world"',
            "<mtext>hello world</mtext>",
        ),
    ],
)
def test_quoted_text_leading_and_trailing_spaces_emit_mspace(
    expr: str, expected_inner: str
) -> None:
    assert normalize_xml(convert(expr)) == normalize_xml(
        f'<math xmlns="http://www.w3.org/1998/Math/MathML">{expected_inner}</math>'
    )


@pytest.mark.parametrize(
    ("expr", "expected_inner"),
    [
        ("1 / oo", "<mfrac><mn>1</mn><mo>∞</mo></mfrac>"),
        ("1 / infty", "<mfrac><mn>1</mn><mo>∞</mo></mfrac>"),
        ("E / hbar", "<mfrac><mi>E</mi><mo>ℏ</mo></mfrac>"),
        ("1 / aleph_0", "<mfrac><mn>1</mn><msub><mo>ℵ</mo><mn>0</mn></msub></mfrac>"),
        (
            "(del f) / (del x)",
            "<mfrac><mrow><mo>∂</mo><mi>f</mi></mrow><mrow><mo>∂</mo><mi>x</mi></mrow></mfrac>",
        ),
    ],
)
def test_constant_symbol_denominators(expr: str, expected_inner: str) -> None:
    elem = convert_to_element(expr, strict=True, xmlns=None)
    assert normalize_xml(convert(expr)) == normalize_xml(
        f'<math xmlns="http://www.w3.org/1998/Math/MathML">{expected_inner}</math>'
    )
    assert elem.tag == "math"
