"""Tests for newly implemented symbols and bug fixes."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    """Removes semantic whitespace to ensure stable string comparisons."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


# ── Bug fixes ────────────────────────────────────────────────────────────────


def test_much_less_than():
    """<< should produce the ≪ (much less than) symbol."""
    res = convert("a << b")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≪</mo><mi>b</mi></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_much_greater_than():
    """>> should produce the ≫ (much greater than) symbol."""
    res = convert("a >> b")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≫</mo><mi>b</mi></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_minus_plus():
    """-+ should produce the ∓ (minus-plus) symbol."""
    res = convert("x -+ y")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>∓</mo><mi>y</mi></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)


# ── New operators ─────────────────────────────────────────────────────────────


def test_centered_dot():
    """cdot should produce the ⋅ (centered dot) symbol."""
    res = convert("a cdot b")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⋅</mo><mi>b</mi></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_up_arrow():
    """uarr should produce ↑."""
    res = convert("uarr")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>↑</mo></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_down_arrow():
    """darr should produce ↓."""
    res = convert("darr")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>↓</mo></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_does_not_exist():
    """!EE should produce ∄ (there does not exist)."""
    res = convert("!EE x")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∄</mo><mi>x</mi></mrow></math>'
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_set_difference():
    """Two backslashes (\\) should produce ∖ (set difference).

    In AsciiMath the set-difference operator is written as two consecutive
    backslashes.  In a Python non-raw string that is "\\\\", which at
    runtime is the 2-character sequence \\.
    """
    res = convert("A \\\\ B")  # runtime value: A \\ B (two backslashes)
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>∖</mo><mi>B</mi></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)


# ── New text styles ───────────────────────────────────────────────────────────


def test_rm_style():
    """rm(...) should wrap content in <mstyle mathvariant="normal">."""
    res = convert("rm(x)")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="normal"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_sf_style():
    """sf(...) should wrap content in <mstyle mathvariant="sans-serif">."""
    res = convert("sf(x)")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="sans-serif"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle></math>'
    assert normalize_xml(res) == normalize_xml(expected)


# ── Existing style operators now use proper mstyle ────────────────────────────


def test_bb_style():
    """bb(...) should produce <mstyle mathvariant="bold">."""
    res = convert("bb(x)")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="bold"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_cc_style():
    """cc(...) should produce <mstyle mathvariant="script">."""
    res = convert("cc(x)")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="script"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_tt_style():
    """tt(...) should produce <mstyle mathvariant="monospace">."""
    res = convert("tt(x)")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="monospace"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_fr_style():
    """fr(...) should produce <mstyle mathvariant="fraktur">."""
    res = convert("fr(x)")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="fraktur"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle></math>'
    assert normalize_xml(res) == normalize_xml(expected)


# ── Angle bracket delimiters ─────────────────────────────────────────────────


def test_angle_brackets():
    """(:...:) should produce ⟨ ... ⟩ angle bracket delimiters."""
    res = convert("(:x:)")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⟨</mo><mi>x</mi><mo>⟩</mo></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_invisible_fence():
    """{:...:} should group without emitting visible bracket glyphs."""
    res = convert("{:x:}")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)
