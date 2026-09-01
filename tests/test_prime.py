"""Test prime notation for derivatives."""

import pytest
from asciimath2mathml import convert


def test_prime_single():
    """Test single prime (first derivative)."""
    result = convert("f'")
    assert "′" in result


def test_prime_double():
    """Test double prime (second derivative)."""
    result = convert("f''")
    assert "″" in result


def test_prime_triple():
    """Test triple prime (third derivative)."""
    result = convert("f'''")
    assert "‴" in result


def test_prime_with_subscript():
    """Test prime with subscript."""
    result = convert("f'_n")
    assert "′" in result