"""Tests for Tier 1.4 Standard TeX Command Aliases."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    """Normalize XML string for strict equality comparison."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_arithmetic_aliases():
    assert normalize_xml(convert("a times b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>×</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a div b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>÷</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("pm x")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>±</mo><mi>x</mi></mrow></math>'
    )
    assert normalize_xml(convert("a ne b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≠</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a le b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≤</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a ge b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≥</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a lt b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>&lt;</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a gt b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>&gt;</mo><mi>b</mi></mrow></math>'
    )


def test_calculus_aliases():
    assert normalize_xml(convert("infty")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∞</mo></math>'
    )
    assert normalize_xml(convert("partial")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∂</mo></math>'
    )
    assert normalize_xml(convert("nabla")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∇</mo></math>'
    )


def test_logic_aliases():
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


def test_set_aliases():
    assert normalize_xml(convert("A subset B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊂</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A supset B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊃</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A subseteq B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊆</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A supseteq B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊇</mo><mi>B</mi></mrow></math>'
    )


def test_identifier_preservation_with_tex_aliases():
    """Ensure identifier prefixes matching TeX alias keywords are not corrupted."""
    assert normalize_xml(convert("timesx")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>timesx</mi></math>'
    )
    assert normalize_xml(convert("dividend")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>dividend</mi></math>'
    )
    assert normalize_xml(convert("pma")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>pma</mi></math>'
    )
    assert normalize_xml(convert("new")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>new</mi></math>'
    )
    assert normalize_xml(convert("letter")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>letter</mi></math>'
    )
    assert normalize_xml(convert("get")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>get</mi></math>'
    )
    assert normalize_xml(convert("ltr")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>ltr</mi></math>'
    )
    assert normalize_xml(convert("gtk")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>gtk</mi></math>'
    )
    assert normalize_xml(convert("partialx")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>partialx</mi></math>'
    )
    assert normalize_xml(convert("nablax")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>nablax</mi></math>'
    )
    assert normalize_xml(convert("forallx")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>forallx</mi></math>'
    )
    assert normalize_xml(convert("existsx")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>existsx</mi></math>'
    )
    assert normalize_xml(convert("negate")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>negate</mi></math>'
    )
    assert normalize_xml(convert("subsetx")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>subsetx</mi></math>'
    )
    assert normalize_xml(convert("bottle")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>bottle</mi></math>'
    )
    assert normalize_xml(convert("topic")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>topic</mi></math>'
    )
    assert normalize_xml(convert("circuit")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>circuit</mi></math>'
    )
    assert normalize_xml(convert("approximate")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>approximate</mi></math>'
    )
    assert normalize_xml(convert("precede")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>precede</mi></math>'
    )
    assert normalize_xml(convert("starship")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>starship</mi></math>'
    )
    assert normalize_xml(convert("getting")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>getting</mi></math>'
    )
    assert normalize_xml(convert("mathbfx")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>mathbfx</mi></math>'
    )
    assert normalize_xml(convert("overparenting")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>overparenting</mi></math>'
    )


def test_logic_lattice_aliases():
    assert normalize_xml(convert("bot")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⊥</mo></math>'
    )
    assert normalize_xml(convert("top")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⊤</mo></math>'
    )
    assert normalize_xml(convert("P vdash Q")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>P</mi><mo>⊢</mo><mi>Q</mi></mrow></math>'
    )
    assert normalize_xml(convert("P models Q")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>P</mi><mo>⊨</mo><mi>Q</mi></mrow></math>'
    )
    assert normalize_xml(convert("P wedge Q")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>P</mi><mo>∧</mo><mi>Q</mi></mrow></math>'
    )
    assert normalize_xml(convert("P vee Q")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>P</mi><mo>∨</mo><mi>Q</mi></mrow></math>'
    )


def test_binary_relational_aliases():
    assert normalize_xml(convert("f circ g")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>f</mi><mo>∘</mo><mi>g</mi></mrow></math>'
    )
    assert normalize_xml(convert("A oplus B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊕</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A otimes B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊗</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A odot B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊙</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A ltimes B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⋉</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A rtimes B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⋊</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A bowtie B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⋈</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("x approx y")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>≈</mo><mi>y</mi></mrow></math>'
    )
    assert normalize_xml(convert("x cong y")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>≅</mo><mi>y</mi></mrow></math>'
    )
    assert normalize_xml(convert("x equiv y")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>≡</mo><mi>y</mi></mrow></math>'
    )
    assert normalize_xml(convert("x propto y")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>∝</mo><mi>y</mi></mrow></math>'
    )
    assert normalize_xml(convert("a prec b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≺</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a succ b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≻</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a preceq b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⪯</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a succeq b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⪰</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a ast b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>∗</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a star b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⋆</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("triangle ABC")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>△</mo><mi>ABC</mi></mrow></math>'
    )


def test_arrow_aliases():
    assert normalize_xml(convert("A rightarrow B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>→</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A leftarrow B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>←</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A leftrightarrow B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>↔</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("uparrow x")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>↑</mo><mi>x</mi></mrow></math>'
    )
    assert normalize_xml(convert("downarrow x")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>↓</mo><mi>x</mi></mrow></math>'
    )
    assert normalize_xml(convert("x gets y")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>←</mo><mi>y</mi></mrow></math>'
    )
    assert normalize_xml(convert("A rightarrowtail B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>↣</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A twoheadrightarrow B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>↠</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A twoheadrightarrowtail B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⤖</mo><mi>B</mi></mrow></math>'
    )


def test_font_style_aliases():
    # mathbf
    assert normalize_xml(convert("mathbf(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="bold"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle></math>'
    )
    assert normalize_xml(convert('mathbf "hello"')) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="bold"><mtext>hello</mtext></mstyle></math>'
    )
    # mathbb
    assert normalize_xml(convert("mathbb(R)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="double-struck"><mrow><mo>(</mo><mi>R</mi><mo>)</mo></mrow></mstyle></math>'
    )
    assert normalize_xml(convert('mathbb "Z"')) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="double-struck"><mtext>Z</mtext></mstyle></math>'
    )
    # mathcal
    assert normalize_xml(convert("mathcal(L)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="script"><mrow><mo>(</mo><mi>L</mi><mo>)</mo></mrow></mstyle></math>'
    )
    assert normalize_xml(convert('mathcal "F"')) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="script"><mtext>F</mtext></mstyle></math>'
    )
    # mathtt
    assert normalize_xml(convert("mathtt(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="monospace"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle></math>'
    )
    assert normalize_xml(convert('mathtt "code"')) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="monospace"><mtext>code</mtext></mstyle></math>'
    )
    # mathfrak
    assert normalize_xml(convert("mathfrak(g)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="fraktur"><mrow><mo>(</mo><mi>g</mi><mo>)</mo></mrow></mstyle></math>'
    )
    assert normalize_xml(convert('mathfrak "Lie"')) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="fraktur"><mtext>Lie</mtext></mstyle></math>'
    )
    # mathsf
    assert normalize_xml(convert("mathsf(S)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="sans-serif"><mrow><mo>(</mo><mi>S</mi><mo>)</mo></mrow></mstyle></math>'
    )
    assert normalize_xml(convert('mathsf "text"')) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="sans-serif"><mtext>text</mtext></mstyle></math>'
    )


def test_overparen_alias():
    res_paren = convert("overparen(AB)")
    expected_paren = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mrow><mo>(</mo><mi>AB</mi><mo>)</mo></mrow><mo>⌒</mo></mover></math>'
    assert normalize_xml(res_paren) == normalize_xml(expected_paren)
    # Must match overarc output identically
    assert normalize_xml(convert("overparen(x+y)")) == normalize_xml(convert("overarc(x+y)"))
