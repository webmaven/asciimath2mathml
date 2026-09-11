"""Test accent symbols (hat, bar, vec, tilde, dot, ddot, ul)."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_hat():
    """Test hat accent."""
    result = convert("hat x")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mi>x</mi><mo>̂</mo></mover></math>'
    )
    assert normalize_xml(result) == normalize_xml(expected)


def test_bar():
    """Test bar (overline) accent."""
    result = convert("bar x")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mi>x</mi><mo>̄</mo></mover></math>'
    )
    assert normalize_xml(result) == normalize_xml(expected)


def test_vec():
    """Test vector arrow accent."""
    result = convert("vec x")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mi>x</mi><mo>⃗</mo></mover></math>'
    )
    assert normalize_xml(result) == normalize_xml(expected)


def test_tilde():
    """Test tilde accent."""
    result = convert("tilde x")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mi>x</mi><mo>̃</mo></mover></math>'
    )
    assert normalize_xml(result) == normalize_xml(expected)


def test_dot():
    """Test dot accent (first derivative)."""
    result = convert("dot x")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mi>x</mi><mo>̇</mo></mover></math>'
    )
    assert normalize_xml(result) == normalize_xml(expected)


def test_ddot():
    """Test double dot accent (second derivative)."""
    result = convert("ddot x")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mi>x</mi><mo>̈</mo></mover></math>'
    )
    assert normalize_xml(result) == normalize_xml(expected)


def test_ul():
    """Test underline accent."""
    result = convert("ul x")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><munder><mi>x</mi><mo>̱</mo></munder></math>'
    assert normalize_xml(result) == normalize_xml(expected)
