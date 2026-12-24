"""Tests for arithmetic, relational, logical, set, arrow, geometry, and punctuation operators."""

from __future__ import annotations

import xml.etree.ElementTree as ET

import pytest

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    """Round-trip through ElementTree to normalize XML string comparisons."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


# ── Arithmetic, star, circled & composition operators ────────────────────────


def test_arithmetic_and_star_operators() -> None:
    assert normalize_xml(convert("a xx b -: c ~~ d -= e")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mi>a</mi><mo>×</mo><mi>b</mi><mo>÷</mo><mi>c</mi><mo>≈</mo><mi>d</mi><mo>≡</mo><mi>e</mi></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("a times b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>×</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a div b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>÷</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("x +- y")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>±</mo><mi>y</mi></mrow></math>'
    )
    assert normalize_xml(convert("pm x")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>±</mo><mi>x</mi></mrow></math>'
    )
    assert normalize_xml(convert("x -+ y")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>∓</mo><mi>y</mi></mrow></math>'
    )
    assert normalize_xml(convert("a cdot b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⋅</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a ** b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>∗</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a ast b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>∗</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a *** b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⋆</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a star b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⋆</mo><mi>b</mi></mrow></math>'
    )


def test_circled_and_composition_operators() -> None:
    assert normalize_xml(convert("a o+ b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⊕</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("A oplus B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊕</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("a o- b = a ominus b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mi>a</mi><mo>⊖</mo><mi>b</mi><mo>=</mo><mi>a</mi><mo>⊖</mo><mi>b</mi></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("a ox b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⊗</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("A otimes B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊗</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("a o. b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⊙</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("A odot B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊙</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("f @ g")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>f</mi><mo>∘</mo><mi>g</mi></mrow></math>'
    )
    assert normalize_xml(convert("f circ g")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>f</mi><mo>∘</mo><mi>g</mi></mrow></math>'
    )
    assert normalize_xml(convert("(a o+ b) ox c")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mrow><mo>(</mo><mrow><mi>a</mi><mo>⊕</mo><mi>b</mi></mrow><mo>)</mo></mrow><mo>⊗</mo><mi>c</mi></mrow></math>'
    )


# ── Relational, comparison & ordering operators ──────────────────────────────


def test_relational_and_ordering_operators() -> None:
    pairs = [
        ("a != b", "≠"),
        ("a ne b", "≠"),
        ("a <= b", "<="),
        ("a le b", "≤"),
        ("a ge b", "≥"),
        ("a lt b", "<"),
        ("a gt b", ">"),
        ("a << b", "≪"),
        ("a mlt b", "≪"),
        ("a >> b", "≫"),
        ("a mgt b", "≫"),
        ("a ~= b", "≅"),
        ("a cong b", "≅"),
        ("a approx b", "≈"),
        ("a equiv b", "≡"),
        ("a prop b", "∝"),
        ("a propto b", "∝"),
        ("a -< b", "≺"),
        ("a prec b", "≺"),
        ("a >- b", "≻"),
        ("a succ b", "≻"),
        ("a -<= b", "⪯"),
        ("a preceq b", "⪯"),
        ("a >-= b", "⪰"),
        ("a succeq b", "⪰"),
    ]
    for expr, op_text in pairs:
        escaped = op_text.replace("<", "&lt;").replace(">", "&gt;")
        assert normalize_xml(convert(expr)) == normalize_xml(
            f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>{escaped}</mo><mi>b</mi></mrow></math>'
        )


# ── Logic, lattice & turnstile operators ─────────────────────────────────────


def test_logic_lattice_and_turnstiles() -> None:
    assert normalize_xml(convert("A and B or not C")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mi>A</mi><mo>∧</mo><mi>B</mi><mo>∨</mo><mo>¬</mo><mi>C</mi></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("AA x : P(x) and EE y : Q(y)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>∀</mo><mi>x</mi><mo>:</mo><mi>P</mi><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow>"
        "<mo>∧</mo><mo>∃</mo><mi>y</mi><mo>:</mo><mi>Q</mi><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("!EE x")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∄</mo><mi>x</mi></mrow></math>'
    )
    assert normalize_xml(convert("forall x")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∀</mo><mi>x</mi></mrow></math>'
    )
    assert normalize_xml(convert("exists y")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∃</mo><mi>y</mi></mrow></math>'
    )
    assert normalize_xml(convert("neg P")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>¬</mo><mi>P</mi></mrow></math>'
    )
    assert normalize_xml(convert("P implies Q")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>P</mi><mo>⇒</mo><mi>Q</mi></mrow></math>'
    )
    assert normalize_xml(convert("P iff Q")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>P</mi><mo>⇔</mo><mi>Q</mi></mrow></math>'
    )
    assert normalize_xml(convert("therefore")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∴</mo></math>'
    )
    assert normalize_xml(convert("because")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∵</mo></math>'
    )
    assert normalize_xml(convert(":. x = 1 :' y = 2")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>∴</mo><mi>x</mi><mo>=</mo><mn>1</mn><mo>∵</mo><mi>y</mi><mo>=</mo><mn>2</mn></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("a ^^ b vv c")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>∧</mo><mi>b</mi><mo>∨</mo><mi>c</mi></mrow></math>'
    )
    assert normalize_xml(convert("P wedge Q")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>P</mi><mo>∧</mo><mi>Q</mi></mrow></math>'
    )
    assert normalize_xml(convert("P vee Q")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>P</mi><mo>∨</mo><mi>Q</mi></mrow></math>'
    )
    for tok, glyph in (("_|_", "⊥"), ("bot", "⊥"), ("TT", "⊤"), ("top", "⊤")):
        assert normalize_xml(convert(tok)) == normalize_xml(
            f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>{glyph}</mo></math>'
        )
    for op, glyph in (("|--", "⊢"), ("vdash", "⊢"), ("|==", "⊨"), ("models", "⊨")):
        assert normalize_xml(convert(f"P {op} Q")) == normalize_xml(
            f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>P</mi><mo>{glyph}</mo><mi>Q</mi></mrow></math>'
        )


# ── Set theory operators ─────────────────────────────────────────────────────


def test_set_theory_operators() -> None:
    pairs = [
        ("in", "∈"),
        ("!in", "∉"),
        ("notin", "∉"),
        ("ni", "∋"),
        ("sub", "⊂"),
        ("subset", "⊂"),
        ("sup", "⊃"),
        ("supset", "⊃"),
        ("sube", "⊆"),
        ("subseteq", "⊆"),
        ("supe", "⊇"),
        ("supseteq", "⊇"),
        ("nn", "∩"),
        ("cap", "∩"),
        ("uu", "∪"),
        ("cup", "∪"),
    ]
    for op, glyph in pairs:
        assert normalize_xml(convert(f"A {op} B")) == normalize_xml(
            f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>{glyph}</mo><mi>B</mi></mrow></math>'
        )
    assert normalize_xml(convert("emptyset")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∅</mo></math>'
    )
    assert normalize_xml(convert("A \\\\ B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>∖</mo><mi>B</mi></mrow></math>'
    )


# ── Arrows, semidirect products, geometry & punctuation ──────────────────────


@pytest.mark.parametrize(
    ("source", "expected_char"),
    [
        ("uarr", "↑"),
        ("uparrow", "↑"),
        ("darr", "↓"),
        ("downarrow", "↓"),
        ("lArr", "⇐"),
        ("Leftarrow", "⇐"),
        ("rArr", "⇒"),
        ("Rightarrow", "⇒"),
        ("uArr", "⇑"),
        ("Uparrow", "⇑"),
        ("dArr", "⇓"),
        ("Downarrow", "⇓"),
        ("hArr", "⇔"),
        ("Leftrightarrow", "⇔"),
    ],
)
def test_standalone_arrow_symbols(source: str, expected_char: str) -> None:
    assert normalize_xml(convert(source)) == normalize_xml(
        f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>{expected_char}</mo></math>'
    )


def test_binary_arrows_and_semidirect_products() -> None:
    assert normalize_xml(convert("a <- b -> c |-> d <-> e <=> f")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mi>a</mi><mo>←</mo><mi>b</mi><mo>→</mo><mi>c</mi><mo>↦</mo><mi>d</mi>"
        "<mo>↔</mo><mi>e</mi><mo>⇔</mo><mi>f</mi></mrow>"
        "</math>"
    )
    pairs = [
        ("rarr", "→"),
        ("rightarrow", "→"),
        ("larr", "←"),
        ("leftarrow", "←"),
        ("gets", "←"),
        ("harr", "↔"),
        ("leftrightarrow", "↔"),
        ("=>", "⇒"),
        ("lArr", "⇐"),
        (">->", "↣"),
        ("rightarrowtail", "↣"),
        ("->>", "↠"),
        ("twoheadrightarrow", "↠"),
        (">->>", "⤖"),
        ("twoheadrightarrowtail", "⤖"),
        ("|><", "⋉"),
        ("ltimes", "⋉"),
        ("><|", "⋊"),
        ("rtimes", "⋊"),
        ("|><|", "⋈"),
        ("bowtie", "⋈"),
        ("><", "⋄"),
    ]
    for op, glyph in pairs:
        assert normalize_xml(convert(f"A {op} B")) == normalize_xml(
            f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>{glyph}</mo><mi>B</mi></mrow></math>'
        )


def test_geometry_and_punctuation_symbols() -> None:
    assert normalize_xml(convert("/_ ABC")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∠</mo><mi>ABC</mi></mrow></math>'
    )
    assert normalize_xml(convert("/_\\ ABC")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>△</mo><mi>ABC</mi></mrow></math>'
    )
    assert normalize_xml(convert("triangle ABC")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>△</mo><mi>ABC</mi></mrow></math>'
    )
    assert normalize_xml(convert("frown")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⌢</mo></math>'
    )
    assert normalize_xml(convert("f(x, y); 100%")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mi>f</mi><mrow><mo>(</mo><mrow><mi>x</mi><mo>,</mo><mi>y</mi></mrow><mo>)</mo></mrow>"
        "<mo>;</mo><mn>100</mn><mo>%</mo></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("n! = n(n - 1)!")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mi>n</mi><mo>!</mo><mo>=</mo><mi>n</mi>"
        "<mrow><mo>(</mo><mrow><mi>n</mi><mo>-</mo><mn>1</mn></mrow><mo>)</mo></mrow>"
        "<mo>!</mo></mrow>"
        "</math>"
    )


# ── Identifier prefix preservation ───────────────────────────────────────────


@pytest.mark.parametrize(
    "identifier",
    [
        "oxygen",
        "mltx",
        "TTable",
        "rarra",
        "larry",
        "harrow",
        "frowning",
        "timesx",
        "dividend",
        "pma",
        "new",
        "letter",
        "get",
        "ltr",
        "gtk",
        "partialx",
        "nablax",
        "forallx",
        "existsx",
        "negate",
        "subsetx",
        "bottle",
        "topic",
        "circuit",
        "approximate",
        "precede",
        "starship",
        "getting",
        "mathbfx",
        "overparenting",
        "colored",
        "cancellation",
        "oversetting",
        "ubraces",
    ],
)
def test_identifier_prefixes_are_not_swallowed_by_keywords(identifier: str) -> None:
    assert normalize_xml(convert(identifier)) == normalize_xml(
        f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>{identifier}</mi></math>'
    )
    assert normalize_xml(convert("o + b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>o</mi><mo>+</mo><mi>b</mi></mrow></math>'
    )
