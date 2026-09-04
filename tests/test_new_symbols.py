"""Tests for newly implemented symbols and bug fixes."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    """Removes semantic whitespace to ensure stable string comparisons."""
    try:
        root = ET.fromstring(xml_str)
        return ET.tostring(root, encoding="unicode", method="xml")
    except Exception:
        return xml_str


# ── Bug fixes ────────────────────────────────────────────────────────────────

def test_much_less_than():
    """<< should produce the ≪ (much less than) symbol."""
    res = convert("a << b")
    assert "<mo>≪</mo>" in res


def test_much_greater_than():
    """>> should produce the ≫ (much greater than) symbol."""
    res = convert("a >> b")
    assert "<mo>≫</mo>" in res


def test_minus_plus():
    """-+ should produce the ∓ (minus-plus) symbol."""
    res = convert("x -+ y")
    assert "<mo>∓</mo>" in res


# ── New operators ─────────────────────────────────────────────────────────────

def test_centered_dot():
    """cdot should produce the ⋅ (centered dot) symbol."""
    res = convert("a cdot b")
    assert "<mo>⋅</mo>" in res


def test_up_arrow():
    """uarr should produce ↑."""
    res = convert("uarr")
    assert "<mo>↑</mo>" in res


def test_down_arrow():
    """darr should produce ↓."""
    res = convert("darr")
    assert "<mo>↓</mo>" in res


def test_does_not_exist():
    """!EE should produce ∄ (there does not exist)."""
    res = convert("!EE x")
    assert "<mo>∄</mo>" in res


def test_set_difference():
    """Two backslashes (\\) should produce ∖ (set difference).

    In AsciiMath the set-difference operator is written as two consecutive
    backslashes.  In a Python non-raw string that is "\\\\", which at
    runtime is the 2-character sequence \\.
    """
    res = convert("A \\\\ B")   # runtime value: A \\ B (two backslashes)
    assert "<mo>∖</mo>" in res


# ── New text styles ───────────────────────────────────────────────────────────

def test_rm_style():
    """rm(...) should wrap content in <mstyle mathvariant="normal">."""
    res = convert("rm(x)")
    assert 'mathvariant="normal"' in res
    assert "<mi>x</mi>" in res


def test_sf_style():
    """sf(...) should wrap content in <mstyle mathvariant="sans-serif">."""
    res = convert("sf(x)")
    assert 'mathvariant="sans-serif"' in res
    assert "<mi>x</mi>" in res


# ── Existing style operators now use proper mstyle ────────────────────────────

def test_bb_style():
    """bb(...) should produce <mstyle mathvariant="bold">."""
    res = convert("bb(x)")
    assert 'mathvariant="bold"' in res


def test_cc_style():
    """cc(...) should produce <mstyle mathvariant="script">."""
    res = convert("cc(x)")
    assert 'mathvariant="script"' in res


def test_tt_style():
    """tt(...) should produce <mstyle mathvariant="monospace">."""
    res = convert("tt(x)")
    assert 'mathvariant="monospace"' in res


def test_fr_style():
    """fr(...) should produce <mstyle mathvariant="fraktur">."""
    res = convert("fr(x)")
    assert 'mathvariant="fraktur"' in res


# ── Angle bracket delimiters ─────────────────────────────────────────────────

def test_angle_brackets():
    """(:...:) should produce ⟨ ... ⟩ angle bracket delimiters."""
    res = convert("(:x:)")
    assert "<mo>⟨</mo>" in res
    assert "<mo>⟩</mo>" in res
    assert "<mi>x</mi>" in res


def test_invisible_fence():
    """{:...:} should group without emitting visible bracket glyphs."""
    res = convert("{:x:}")
    # No visible brackets — just the inner content
    assert "<mi>x</mi>" in res
    assert "⟨" not in res
    assert "⟩" not in res
    assert "<mo>{</mo>" not in res
    assert "<mo>}</mo>" not in res
