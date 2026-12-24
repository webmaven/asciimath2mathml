"""Tests for accents, font styles, text unary operators, stacking, braces, cancel, and color."""

from __future__ import annotations

import xml.etree.ElementTree as ET

import pytest

from asciimath2mathml import convert, convert_to_element


def normalize_xml(xml_str: str) -> str:
    """Round-trip through ElementTree to normalize XML string comparisons."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


# ── Accents (`hat`, `bar`, `vec`, `tilde`, `dot`, `ddot`, `ul`) ──────────────


@pytest.mark.parametrize(
    ("op", "glyph"),
    [
        ("hat", "̂"),
        ("bar", "̄"),
        ("vec", "⃗"),
        ("tilde", "̃"),
        ("dot", "̇"),
        ("ddot", "̈"),
    ],
)
def test_over_accents(op: str, glyph: str) -> None:
    assert normalize_xml(convert(f"{op} x")) == normalize_xml(
        f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mi>x</mi><mo>{glyph}</mo></mover></math>'
    )


def test_underline_accent() -> None:
    assert normalize_xml(convert("ul x")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><munder><mi>x</mi><mo>̱</mo></munder></math>'
    )


# ── Font style commands & compound `text(...)` ───────────────────────────────


@pytest.mark.parametrize(
    ("cmd", "variant"),
    [
        ("rm", "normal"),
        ("sf", "sans-serif"),
        ("mathsf", "sans-serif"),
        ("bb", "bold"),
        ("mathbf", "bold"),
        ("bbb", "double-struck"),
        ("mathbb", "double-struck"),
        ("cc", "script"),
        ("mathcal", "script"),
        ("tt", "monospace"),
        ("mathtt", "monospace"),
        ("fr", "fraktur"),
        ("mathfrak", "fraktur"),
    ],
)
def test_font_style_operators(cmd: str, variant: str) -> None:
    assert normalize_xml(convert(f"{cmd}(x)")) == normalize_xml(
        f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="{variant}"><mi>x</mi></mstyle></math>'
    )
    assert normalize_xml(convert(f'{cmd} "hello"')) == normalize_xml(
        f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="{variant}"><mtext>hello</mtext></mstyle></math>'
    )


@pytest.mark.parametrize(
    ("expr", "expected_text"),
    [
        ("text(a+b)", "a+b"),
        ("text(x^2)", "x2"),
        ("text(hello)", "hello"),
    ],
)
def test_compound_text_unary_creates_flat_mtext(expr: str, expected_text: str) -> None:
    math = convert_to_element(expr, strict=True)
    mtext = math.find(".//mtext")
    assert mtext is not None
    assert list(mtext) == []
    assert mtext.text == expected_text


# ── Stacking (`stackrel`, `overset`, `underset`), braces, arcs, cancel & color ──


def test_stackrel_overset_and_underset() -> None:
    assert normalize_xml(convert('stackrel("def")(=)')) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mover><mo>=</mo><mtext>def</mtext></mover>"
        "</math>"
    )
    assert normalize_xml(convert("stackrel(a)(->)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mover><mo>→</mo><mi>a</mi></mover>"
        "</math>"
    )
    assert normalize_xml(convert("overset(a)(b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mi>b</mi><mi>a</mi></mover></math>'
    )
    assert normalize_xml(convert("underset(a)(b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><munder><mi>b</mi><mi>a</mi></munder></math>'
    )


def test_braces_and_arcs() -> None:
    expected_u = '<math xmlns="http://www.w3.org/1998/Math/MathML"><munder><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>⏟</mo></munder></math>'
    assert normalize_xml(convert("ubrace(a + b)")) == normalize_xml(expected_u)
    assert normalize_xml(convert("underbrace(a + b)")) == normalize_xml(expected_u)

    expected_o = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>⏞</mo></mover></math>'
    assert normalize_xml(convert("obrace(a + b)")) == normalize_xml(expected_o)
    assert normalize_xml(convert("overbrace(a + b)")) == normalize_xml(expected_o)

    expected_u_lbl = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<munder><munder><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>⏟</mo></munder><mtext>k times</mtext></munder>"
        "</math>"
    )
    assert normalize_xml(convert('ubrace(a + b)_("k times")')) == normalize_xml(expected_u_lbl)
    assert normalize_xml(convert('underbrace(a + b)_("k times")')) == normalize_xml(expected_u_lbl)

    expected_o_lbl = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mover><mover><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>⏞</mo></mover><mtext>sum</mtext></mover>"
        "</math>"
    )
    assert normalize_xml(convert('obrace(a + b)^("sum")')) == normalize_xml(expected_o_lbl)
    assert normalize_xml(convert('overbrace(a + b)^("sum")')) == normalize_xml(expected_o_lbl)

    expected_arc = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mi>AB</mi><mo>⌒</mo></mover></math>'
    assert normalize_xml(convert("overarc(AB)")) == normalize_xml(expected_arc)
    assert normalize_xml(convert("overparen(AB)")) == normalize_xml(expected_arc)
    assert normalize_xml(convert("overparen(x+y)")) == normalize_xml(convert("overarc(x+y)"))


def test_cancel_color_and_nested_layout() -> None:
    assert normalize_xml(convert("cancel(x + 1)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><menclose notation="updiagonalstrike"><mrow><mi>x</mi><mo>+</mo><mn>1</mn></mrow></menclose></math>'
    )
    assert normalize_xml(convert("color(red)(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathcolor="red"><mi>x</mi></mstyle></math>'
    )
    assert normalize_xml(convert('color("blue")(x)')) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathcolor="blue"><mi>x</mi></mstyle></math>'
    )
    assert normalize_xml(convert("cancel(color(green)(x))")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        '<menclose notation="updiagonalstrike">'
        '<mstyle mathcolor="green"><mi>x</mi></mstyle>'
        "</menclose>"
        "</math>"
    )
