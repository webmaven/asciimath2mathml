"""Test set theory symbols."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_element_of():
    """Test element of symbol."""
    result = convert("x in S")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>∈</mo><mi>S</mi></mrow></math>'
    assert normalize_xml(result) == normalize_xml(expected)


def test_not_element_of():
    """Test not element of symbol."""
    result = convert("x !in S")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>∉</mo><mi>S</mi></mrow></math>'
    assert normalize_xml(result) == normalize_xml(expected)


def test_empty_set():
    """Test empty set symbol."""
    result = convert("emptyset")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∅</mo></math>'
    assert normalize_xml(result) == normalize_xml(expected)


def test_subset():
    """Test subset symbol."""
    result = convert("A sub B")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊂</mo><mi>B</mi></mrow></math>'
    assert normalize_xml(result) == normalize_xml(expected)


def test_superset():
    """Test superset symbol."""
    result = convert("A sup B")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⊃</mo><mi>B</mi></mrow></math>'
    assert normalize_xml(result) == normalize_xml(expected)


def test_intersection():
    """Test intersection symbol."""
    result = convert("A nn B")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>∩</mo><mi>B</mi></mrow></math>'
    assert normalize_xml(result) == normalize_xml(expected)


def test_union():
    """Test union symbol."""
    result = convert("A uu B")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>∪</mo><mi>B</mi></mrow></math>'
    assert normalize_xml(result) == normalize_xml(expected)
