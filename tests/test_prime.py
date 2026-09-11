"""Test prime notation for derivatives."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_prime_single():
    """Test single prime (first derivative)."""
    result = convert("f'")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msup><mi>f</mi><mo>′</mo></msup></math>'
    )
    assert normalize_xml(result) == normalize_xml(expected)


def test_prime_double():
    """Test double prime (second derivative)."""
    result = convert("f''")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msup><mi>f</mi><mo>″</mo></msup></math>'
    )
    assert normalize_xml(result) == normalize_xml(expected)


def test_prime_triple():
    """Test triple prime (third derivative)."""
    result = convert("f'''")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msup><mi>f</mi><mo>‴</mo></msup></math>'
    )
    assert normalize_xml(result) == normalize_xml(expected)


def test_prime_with_subscript():
    """Test prime with subscript."""
    result = convert("f'_n")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><msub><msup><mi>f</mi><mo>′</mo></msup><mi>n</mi></msub></math>'
    assert normalize_xml(result) == normalize_xml(expected)
