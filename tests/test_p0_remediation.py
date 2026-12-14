"""P0 remediation regression tests for asciimath2mathml (asciimath2mathml#5)."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from unittest.mock import patch

import pytest

from asciimath2mathml import convert_to_element
from asciimath2mathml.transformer import MathMLTransformer


class TestExceptionNarrowing:
    """Internal non-parse exceptions must propagate instead of being swallowed."""

    def test_internal_error_propagates_when_strict_false(self) -> None:
        with (
            patch.object(MathMLTransformer, "transform", side_effect=RuntimeError("boom")),
            pytest.raises(RuntimeError, match="boom"),
        ):
            convert_to_element("a + b", strict=False)

    def test_internal_error_propagates_when_strict_true(self) -> None:
        with (
            patch.object(MathMLTransformer, "transform", side_effect=ValueError("internal")),
            pytest.raises(ValueError, match="internal"),
        ):
            convert_to_element("a + b", strict=True)


class TestLargeOperatorSubscript:
    """Large operators with subscript-only must emit <munder> consistently with sub_sup."""

    @pytest.mark.parametrize(
        ("expr", "op_glyph"),
        [
            ("sum_i", "∑"),
            ("prod_i", "∏"),
            ("int_0", "∫"),
            ("oint_C", "∮"),
            ("iint_D", "∬"),
            ("iiint_V", "∭"),
        ],
    )
    def test_large_op_subscript_uses_munder(self, expr: str, op_glyph: str) -> None:
        math = convert_to_element(expr)
        munder = math.find(".//munder")
        assert munder is not None, (
            f"Expected <munder> for {expr}, got {ET.tostring(math, encoding='unicode')}"
        )
        assert munder[0].tag == "mo"
        assert munder[0].text == op_glyph


class TestCompoundTextUnary:
    """Compound text(...) expressions must emit valid <mtext> without child elements."""

    @pytest.mark.parametrize(
        ("expr", "expected_text"),
        [
            ("text(a+b)", "(a+b)"),
            ("text(x^2)", "(x2)"),
            ("text(hello)", "(hello)"),
        ],
    )
    def test_compound_text_creates_flat_mtext(self, expr: str, expected_text: str) -> None:
        math = convert_to_element(expr)
        mtext = math.find(".//mtext")
        assert mtext is not None, (
            f"Expected <mtext> for {expr}, got {ET.tostring(math, encoding='unicode')}"
        )
        assert list(mtext) == [], (
            f"<mtext> must not have child elements: {ET.tostring(mtext, encoding='unicode')}"
        )
        assert mtext.text == expected_text


class TestMatrixParity:
    """1-row vs multi-row [...] matrix parity with _build_matrix."""

    def test_single_row_and_multi_row_bmatrix(self) -> None:
        single = convert_to_element("[[a, b]]")
        mtable_s = single.find(".//mtable")
        assert mtable_s is not None
        assert len(mtable_s.findall("mtr")) == 1
        assert len(mtable_s.findall("mtr/mtd")) == 2

        multi = convert_to_element("[[a, b], [c, d]]")
        mtable_m = multi.find(".//mtable")
        assert mtable_m is not None
        assert len(mtable_m.findall("mtr")) == 2
        assert len(mtable_m.findall("mtr/mtd")) == 4
