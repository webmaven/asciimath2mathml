"""Test partial derivative and nabla symbols."""

import pytest
from asciimath2mathml import convert


def test_partial():
    """Test partial derivative symbol."""
    result = convert("del")
    assert "∂" in result


def test_nabla():
    """Test nabla/gradient symbol."""
    result = convert("grad")
    assert "∇" in result