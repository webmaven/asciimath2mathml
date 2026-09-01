"""Test set theory symbols."""

import pytest
from asciimath2mathml import convert


def test_element_of():
    """Test element of symbol."""
    result = convert("x in S")
    assert "∈" in result


def test_not_element_of():
    """Test not element of symbol."""
    result = convert("x !in S")
    assert "∉" in result


def test_empty_set():
    """Test empty set symbol."""
    result = convert("emptyset")
    assert "∅" in result


def test_subset():
    """Test subset symbol."""
    result = convert("A sub B")
    assert "⊂" in result


def test_superset():
    """Test superset symbol."""
    result = convert("A sup B")
    assert "⊃" in result


def test_intersection():
    """Test intersection symbol."""
    result = convert("A nn B")
    assert "∩" in result


def test_union():
    """Test union symbol."""
    result = convert("A uu B")
    assert "∪" in result