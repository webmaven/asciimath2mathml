"""Tests for Tier 1.2 & 1.3 blackboard bold sets, constants, ellipses and Greek letter variants."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    """Normalize XML string for strict equality comparison."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_blackboard_bold_number_sets():
    assert normalize_xml(convert("CC")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>ℂ</mi></math>'
    )
    assert normalize_xml(convert("NN")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>ℕ</mi></math>'
    )
    assert normalize_xml(convert("QQ")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>ℚ</mi></math>'
    )
    assert normalize_xml(convert("RR")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>ℝ</mi></math>'
    )
    assert normalize_xml(convert("ZZ")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>ℤ</mi></math>'
    )


def test_blackboard_bold_in_expressions():
    assert normalize_xml(convert("x in RR")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>∈</mo><mi>ℝ</mi></mrow></math>'
    )
    assert normalize_xml(convert("n in NN")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>n</mi><mo>∈</mo><mi>ℕ</mi></mrow></math>'
    )
    assert normalize_xml(convert("z in ZZ")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>z</mi><mo>∈</mo><mi>ℤ</mi></mrow></math>'
    )
    assert normalize_xml(convert("q in QQ")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>q</mi><mo>∈</mo><mi>ℚ</mi></mrow></math>'
    )
    assert normalize_xml(convert("z in CC")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>z</mi><mo>∈</mo><mi>ℂ</mi></mrow></math>'
    )


def test_ellipses():
    assert normalize_xml(convert("cdots")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋯</mo></math>'
    )
    assert normalize_xml(convert("vdots")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋮</mo></math>'
    )
    assert normalize_xml(convert("ddots")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋱</mo></math>'
    )


def test_ellipses_in_expression():
    assert normalize_xml(convert("a + cdots + b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>+</mo><mo>⋯</mo><mo>+</mo><mi>b</mi></mrow></math>'
    )


def test_constants_and_shapes():
    assert normalize_xml(convert("aleph")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>ℵ</mo></math>'
    )
    assert normalize_xml(convert("diamond")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>◇</mo></math>'
    )
    assert normalize_xml(convert("square")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>□</mo></math>'
    )
    assert normalize_xml(convert("O/")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∅</mo></math>'
    )


def test_constants_in_expressions():
    assert normalize_xml(convert("aleph_0")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msub><mo>ℵ</mo><mn>0</mn></msub></math>'
    )
    assert normalize_xml(convert("A nn B = O/")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>∩</mo><mi>B</mi><mo>=</mo><mo>∅</mo></mrow></math>'
    )


def test_greek_variants():
    assert normalize_xml(convert("varepsilon")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>ɛ</mi></math>'
    )
    assert normalize_xml(convert("vartheta")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>ϑ</mi></math>'
    )
    assert normalize_xml(convert("varphi")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>ϕ</mi></math>'
    )


def test_greek_variants_in_expressions():
    assert normalize_xml(convert("varepsilon > 0")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>ɛ</mi><mo>&gt;</mo><mn>0</mn></mrow></math>'
    )


def test_slash_division_and_identifier_preservation():
    # O / 2 with space must be division of O by 2
    assert normalize_xml(convert("O / 2")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mfrac><mi>O</mi><mn>2</mn></mfrac></math>'
    )
    # Identifier prefix preservation
    assert normalize_xml(convert("squarex")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>squarex</mi></math>'
    )
    assert normalize_xml(convert("RRn")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>RRn</mi></math>'
    )
