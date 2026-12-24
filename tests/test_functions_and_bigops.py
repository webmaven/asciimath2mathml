"""Tests for standard mathematical functions, large operators, integrals, and limits."""

from __future__ import annotations

import xml.etree.ElementTree as ET

import pytest

from asciimath2mathml import convert, convert_to_element


def normalize_xml(xml_str: str) -> str:
    """Round-trip through ElementTree to normalize XML string comparisons."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


# ── Trigonometric, hyperbolic, logarithmic & algebraic functions ─────────────


def test_trig_and_inverse_trig_functions() -> None:
    assert normalize_xml(convert("sin(x) + cos(y)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><mo>sin</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>cos</mo><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(convert("cot(x) + sec(y) + csc(z)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><mo>cot</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>sec</mo><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>csc</mo><mrow><mo>(</mo><mi>z</mi><mo>)</mo></mrow></mrow>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(convert("arcsin(x) + arccos(y) + arctan(z)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><mo>arcsin</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>arccos</mo><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>arctan</mo><mrow><mo>(</mo><mi>z</mi><mo>)</mo></mrow></mrow>"
        "</mrow>"
        "</math>"
    )


def test_hyperbolic_and_logarithmic_functions() -> None:
    assert normalize_xml(convert("sinh(x) + cosh(y) + tanh(z) + coth(w)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><mo>sinh</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>cosh</mo><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>tanh</mo><mrow><mo>(</mo><mi>z</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>coth</mo><mrow><mo>(</mo><mi>w</mi><mo>)</mo></mrow></mrow>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(convert("log(x) + ln(y)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><mo>log</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>ln</mo><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "</mrow>"
        "</math>"
    )


def test_function_powers_bases_algebraic_ops_and_standalone_tokens() -> None:
    assert normalize_xml(convert("sin^2(x) + cos^2(x) = 1")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><msup><mo>sin</mo><mn>2</mn></msup><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><msup><mo>cos</mo><mn>2</mn></msup><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>=</mo><mn>1</mn>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(convert("log_2(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><msub><mo>log</mo><mn>2</mn></msub><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("sin_0^2(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><msubsup><mo>sin</mo><mn>0</mn><mn>2</mn></msubsup>"
        "<mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("gcd(a, b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>gcd</mo><mrow><mo>(</mo><mrow><mi>a</mi><mo>,</mo><mi>b</mi></mrow><mo>)</mo></mrow></mrow>"
        "</math>"
    )
    for fn_name in (
        "tan",
        "exp",
        "det",
        "dim",
        "mod",
        "lcm",
        "sech",
        "csch",
        "arcsec",
        "arccsc",
        "arccot",
    ):
        assert normalize_xml(convert(f"{fn_name}(x)")) == normalize_xml(
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            f"<mrow><mo>{fn_name}</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
            "</math>"
        )

    elem = convert_to_element("det", strict=True)
    assert elem[0].tag == "mo" and elem[0].text == "det"
    assert normalize_xml(convert("sin + cos")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>sin</mo><mo>+</mo><mo>cos</mo></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("det = 0")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>det</mo><mo>=</mo><mn>0</mn></mrow>"
        "</math>"
    )


# ── Sums, products, limits, extremal operators & integrals ───────────────────


@pytest.mark.parametrize(
    ("expr", "op_glyph"),
    [
        ("sum_i", "∑"),
        ("prod_i", "∏"),
        ("int_0", "∫"),
        ("oint_C", "∮"),
        ("iint_D", "∬"),
        ("iiint_V", "∭"),
        ("lim_n", "lim"),
        ("min_x", "min"),
        ("max_x", "max"),
        ("inf_S", "inf"),
        ("lub_A", "lub"),
        ("glb_A", "glb"),
    ],
)
def test_underover_operators_subscript_uses_munder(expr: str, op_glyph: str) -> None:
    math = convert_to_element(expr, strict=True)
    munder = math.find(".//munder")
    assert munder is not None
    assert munder[0].tag == "mo"
    assert munder[0].text == op_glyph


def test_sum_integral_and_limit_expressions() -> None:
    assert normalize_xml(convert("sum_(i=1)^n i")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><mi>i</mi></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("sum_{i=1}^n i")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><mi>i</mi></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("int_0^1 x dx")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><munderover><mo>∫</mo><mn>0</mn><mn>1</mn></munderover><mi>x</mi><mi>dx</mi></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("int_a^b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><munderover><mo>∫</mo><mi>a</mi><mi>b</mi></munderover></math>'
    )
    assert normalize_xml(convert("lim_(x->0) (sinx)/x")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><munder><mo>lim</mo><mrow><mi>x</mi><mo>→</mo><mn>0</mn></mrow></munder>"
        "<mfrac><mi>sinx</mi><mi>x</mi></mfrac></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("min_(x in S) f(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><munder><mo>min</mo><mrow><mi>x</mi><mo>∈</mo><mi>S</mi></mrow></munder>"
        "<mi>f</mi><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "</math>"
    )


def test_multiple_integrals() -> None:
    assert normalize_xml(convert("iint")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∬</mo></math>'
    )
    assert normalize_xml(convert("iiint")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∭</mo></math>'
    )
    assert normalize_xml(convert("iint_a^b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><munderover><mo>∬</mo><mi>a</mi><mi>b</mi></munderover></math>'
    )
    assert normalize_xml(convert("iiint_a^b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><munderover><mo>∭</mo><mi>a</mi><mi>b</mi></munderover></math>'
    )
    assert normalize_xml(convert("iint x dx")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∬</mo><mi>x</mi><mi>dx</mi></mrow></math>'
    )
    assert normalize_xml(convert("iiint f dV")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∭</mo><mi>f</mi><mi>dV</mi></mrow></math>'
    )


# ── N-ary set & logic big operators ──────────────────────────────────────────


def test_nary_big_operators_and_limits() -> None:
    pairs = [
        ("nnn", "bigcap", "⋂"),
        ("uuu", "bigcup", "⋃"),
        ("^^^", "bigwedge", "⋀"),
        ("vvv", "bigvee", "⋁"),
    ]
    for short, tex, glyph in pairs:
        assert normalize_xml(convert(short)) == normalize_xml(
            f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>{glyph}</mo></math>'
        )
        assert normalize_xml(convert(tex)) == normalize_xml(
            f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>{glyph}</mo></math>'
        )

        expected_both = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            f"<mrow><munderover><mo>{glyph}</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover>"
            "<msub><mi>A</mi><mi>i</mi></msub></mrow></math>"
        )
        assert normalize_xml(convert(f"{short}_(i=1)^n A_i")) == normalize_xml(expected_both)
        assert normalize_xml(convert(f"{tex}_(i=1)^n A_i")) == normalize_xml(expected_both)

        assert normalize_xml(convert(f"{short}_i A_i")) == normalize_xml(
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            f"<mrow><munder><mo>{glyph}</mo><mi>i</mi></munder><msub><mi>A</mi><mi>i</mi></msub></mrow></math>"
        )

    assert normalize_xml(convert("nnn_(i=1) A_i")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><munder><mo>⋂</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow></munder>"
        "<msub><mi>A</mi><mi>i</mi></msub></mrow></math>"
    )
