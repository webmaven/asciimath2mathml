"""Test accent symbols (hat, bar, vec, tilde, dot, ddot)."""

import pytest
from asciimath2mathml import convert


def test_hat():
    """Test hat accent."""
    result = convert("hat x")
    assert "x̂" in result or "<mover>" in result


def test_bar():
    """Test bar (overline) accent."""
    result = convert("bar x")
    assert "x̄" in result or "<mover>" in result


def test_vec():
    """Test vector arrow accent."""
    result = convert("vec x")
    assert "x⃗" in result or "<mover>" in result


def test_tilde():
    """Test tilde accent."""
    result = convert("tilde x")
    assert "x̃" in result or "<mover>" in result


def test_dot():
    """Test dot accent (first derivative)."""
    result = convert("dot x")
    assert "ẋ" in result or "<mover>" in result


def test_ddot():
    """Test double dot accent (second derivative)."""
    result = convert("ddot x")
    assert "ẍ" in result or "<mover>" in result


def test_ul():
    """Test underline accent."""
    result = convert("ul x")
    assert "x̱" in result or "<munder>" in result