"""Tests for Tier 1.1 relational and binary operators."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    """Normalize XML string for strict equality comparison."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_not_equal_symbol():
    res = convert("a != b")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≠</mo><mi>b</mi></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_approximation_and_order():
    assert normalize_xml(convert("a ~= b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≅</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a -< b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≺</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a >- b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≻</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a -<= b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⪯</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a >-= b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⪰</mo><mi>b</mi></mrow></math>'
    )


def test_double_inequalities_aliases():
    assert normalize_xml(convert("a mlt b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≪</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a mgt b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≫</mo><mi>b</mi></mrow></math>'
    )


def test_circled_operators():
    assert normalize_xml(convert("a o+ b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⊕</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a ox b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⊗</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a o. b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⊙</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("f @ g")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>f</mi><mo>∘</mo><mi>g</mi></mrow></math>'
    )


def test_lattice_logic_constants():
    assert normalize_xml(convert("a ^^ b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>∧</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a vv b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>∨</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("_|_")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⊥</mo></math>'
    )
    assert normalize_xml(convert("TT")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⊤</mo></math>'
    )


def test_star_variants():
    assert normalize_xml(convert("a ** b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>∗</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a *** b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⋆</mo><mi>b</mi></mrow></math>'
    )


def test_identifier_preservation():
    """Ensure identifier prefixes like 'oxygen' and 'mltx' are not swallowed by keywords."""
    assert normalize_xml(convert("oxygen")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>oxygen</mi></math>'
    )
    assert normalize_xml(convert("mltx")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>mltx</mi></math>'
    )
    assert normalize_xml(convert("TTable")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>TTable</mi></math>'
    )
    assert normalize_xml(convert("o + b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>o</mi><mo>+</mo><mi>b</mi></mrow></math>'
    )


def test_complex_expressions():
    """Ensure operator combinations and grouped expressions work correctly."""
    assert normalize_xml(convert("(a o+ b) ox c")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mrow><mo>(</mo><mrow><mi>a</mi><mo>⊕</mo><mi>b</mi></mrow><mo>)</mo></mrow><mo>⊗</mo><mi>c</mi></mrow></math>'
    )
    assert normalize_xml(convert("a ^^ b vv c")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>∧</mo><mi>b</mi><mo>∨</mo><mi>c</mi></mrow></math>'
    )
