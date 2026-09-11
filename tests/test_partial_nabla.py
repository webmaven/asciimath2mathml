"""Test partial derivative and nabla symbols."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_partial():
    """Test partial derivative symbol."""
    result = convert("del")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∂</mo></math>'
    assert normalize_xml(result) == normalize_xml(expected)


def test_nabla():
    """Test nabla/gradient symbol."""
    result = convert("grad")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∇</mo></math>'
    assert normalize_xml(result) == normalize_xml(expected)
