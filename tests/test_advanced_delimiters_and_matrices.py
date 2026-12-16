"""Tests for advanced delimiters, matrix variants, arrow aliases, and multi-integrals.

Covers:
  - Matrix variants: pmatrix (()), b_matrix {{}}, vmatrix |rows|
  - Compound asymmetric delimiters: floor |__…__|, ceiling |~…~|
  - Symmetric fences: abs_val |…|, norm ||…||
  - Functional forms: abs(…), norm(…)
  - Arrow aliases: lArr / Leftarrow (⇐), rArr / Rightarrow (⇒),
                   uArr / Uparrow (⇑), dArr / Downarrow (⇓),
                   hArr / Leftrightarrow (⇔)
  - Multiple integrals: iint (∬), iiint (∭) with sub/sup limits
"""

import xml.etree.ElementTree as ET

import pytest

from asciimath2mathml import convert

# ── helpers ───────────────────────────────────────────────────────────────────


def normalize_xml(xml_str: str) -> str:
    """Round-trip through ElementTree to strip insignificant whitespace."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


# ── Matrix variants ───────────────────────────────────────────────────────────


class TestPmatrix:
    """pmatrix: ((a,b),(c,d)) → ( mtable ) with parenthesis fences."""

    def test_basic_2x2(self):
        res = convert("((a,b),(c,d))")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>(</mo><mtable>"
            "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
            "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
            "</mtable><mo>)</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)

    def test_2x2_row_count(self):
        res = convert("((a,b),(c,d))")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>(</mo><mtable>"
            "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
            "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
            "</mtable><mo>)</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)

    def test_2x3_pmatrix(self):
        res = convert("((1,2,3),(4,5,6))")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>(</mo><mtable>"
            "<mtr><mtd><mn>1</mn></mtd><mtd><mn>2</mn></mtd><mtd><mn>3</mn></mtd></mtr>"
            "<mtr><mtd><mn>4</mn></mtd><mtd><mn>5</mn></mtd><mtd><mn>6</mn></mtd></mtr>"
            "</mtable><mo>)</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)

    def test_fences_are_mo(self):
        """Parenthesis fences must be rendered as <mo> operator elements."""
        res = convert("((a,b),(c,d))")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>(</mo><mtable>"
            "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
            "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
            "</mtable><mo>)</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)


class TestBmatrix:
    """b_matrix (Bmatrix): {{a,b},{c,d}} → { mtable } with brace fences."""

    def test_basic_2x2(self):
        res = convert("{{a,b},{c,d}}")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>{</mo><mtable>"
            "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
            "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
            "</mtable><mo>}</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)

    def test_fences_are_mo(self):
        res = convert("{{a,b},{c,d}}")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>{</mo><mtable>"
            "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
            "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
            "</mtable><mo>}</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)

    def test_2x1_bmatrix(self):
        """Single-element rows should still produce valid mtd cells."""
        res = convert("{{a},{b}}")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>{</mo><mtable>"
            "<mtr><mtd><mi>a</mi></mtd></mtr>"
            "<mtr><mtd><mi>b</mi></mtd></mtr>"
            "</mtable><mo>}</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)


class TestVmatrix:
    """vmatrix: |rows| with bar fences; requires ≥ 2 rows."""

    def test_square_bracket_rows(self):
        res = convert("|[a,b],[c,d]|")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>|</mo><mtable>"
            "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
            "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
            "</mtable><mo>|</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)

    def test_paren_rows(self):
        res = convert("|(a,b),(c,d)|")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>|</mo><mtable>"
            "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
            "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
            "</mtable><mo>|</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)

    def test_fences_are_mo(self):
        res = convert("|[a,b],[c,d]|")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>|</mo><mtable>"
            "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
            "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
            "</mtable><mo>|</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)


# ── Compound asymmetric delimiters ────────────────────────────────────────────


class TestFloorBrackets:
    """|__…__| → ⌊…⌋"""

    def test_simple_identifier(self):
        res = convert("|__ x __|")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌊</mo><mi>x</mi><mo>⌋</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_expression_inside(self):
        res = convert("|__ a + b __|")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌊</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>⌋</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_nested_in_fraction(self):
        """Floor bracket should survive being part of a larger expression."""
        res = convert("|__ n __|  / 2")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mfrac>"
            "<mrow><mo>⌊</mo><mi>n</mi><mo>⌋</mo></mrow>"
            "<mn>2</mn>"
            "</mfrac>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)


class TestCeilingBrackets:
    """|~…~| → ⌈…⌉"""

    def test_simple_identifier(self):
        res = convert("|~ x ~|")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌈</mo><mi>x</mi><mo>⌉</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_expression_inside(self):
        res = convert("|~ a + b ~|")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌈</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>⌉</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)


# ── Symmetric fences: absolute value ─────────────────────────────────────────


class TestAbsVal:
    """|expr| → <mrow><mo>|</mo>…<mo>|</mo></mrow>"""

    def test_single_identifier(self):
        res = convert("|x|")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>|</mo><mi>x</mi><mo>|</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_expression_inside(self):
        res = convert("|a + b|")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>|</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>|</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_functional_abs(self):
        """abs(x) → |(x)| via UNARY_OP handler."""
        res = convert("abs(x)")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>|</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow><mo>|</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_functional_abs_expression(self):
        res = convert("abs(a + b)")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>|</mo><mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow><mo>|</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_abs_in_larger_expression(self):
        """|x| should work inside a sum expression."""
        res = convert("|x| + 1")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mrow><mo>|</mo><mi>x</mi><mo>|</mo></mrow><mo>+</mo><mn>1</mn></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)


# ── Symmetric fences: norm ────────────────────────────────────────────────────


class TestNorm:
    """||expr|| → <mrow><mo>∥</mo>…<mo>∥</mo></mrow>"""

    def test_single_identifier(self):
        res = convert("||x||")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∥</mo><mi>x</mi><mo>∥</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_expression_inside(self):
        res = convert("||a + b||")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∥</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>∥</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_functional_norm(self):
        """norm(x) → ∥(x)∥ via UNARY_OP handler."""
        res = convert("norm(x)")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∥</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow><mo>∥</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_functional_norm_expression(self):
        res = convert("norm(a + b)")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∥</mo><mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow><mo>∥</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_norm_in_larger_expression(self):
        """||x|| should work inside a sum expression."""
        res = convert("||x|| + 1")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mrow><mo>∥</mo><mi>x</mi><mo>∥</mo></mrow><mo>+</mo><mn>1</mn></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_norm_distinct_from_abs(self):
        """||x|| must use ∥ (double bar), not | (single bar)."""
        res = convert("||x||")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∥</mo><mi>x</mi><mo>∥</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)


# ── Arrow aliases ─────────────────────────────────────────────────────────────


class TestArrowAliases:
    """Double-arrow alias operators."""

    @pytest.mark.parametrize(
        "source,expected_char",
        [
            ("lArr", "⇐"),
            ("Leftarrow", "⇐"),
            ("rArr", "⇒"),
            ("Rightarrow", "⇒"),
            ("uArr", "⇑"),
            ("Uparrow", "⇑"),
            ("dArr", "⇓"),
            ("Downarrow", "⇓"),
            ("hArr", "⇔"),
            ("Leftrightarrow", "⇔"),
        ],
    )
    def test_arrow_unicode(self, source, expected_char):
        res = convert(source)
        expected = (
            f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>{expected_char}</mo></math>'
        )
        assert normalize_xml(res) == normalize_xml(expected)

    def test_le_is_not_leftarrow(self):
        """<= must remain ≤ (less-than-or-equal), not ⇐."""
        res = convert("a <= b")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>&lt;=</mo><mi>b</mi></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_larr_in_expression(self):
        """Arrow alias should work mid-expression."""
        res = convert("a lArr b")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⇐</mo><mi>b</mi></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_implies_unchanged(self):
        """=> (existing) should still map to ⇒."""
        res = convert("a => b")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⇒</mo><mi>b</mi></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)


# ── Multiple integrals ────────────────────────────────────────────────────────


class TestMultiIntegrals:
    """iint (∬) and iiint (∭) with optional limits."""

    def test_iint_basic(self):
        res = convert("iint")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∬</mo></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_iiint_basic(self):
        res = convert("iiint")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∭</mo></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_iint_with_subscript(self):
        """iint_D should use munder (consistent with large operators)."""
        res = convert("iint_D")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><munder><mo>∬</mo><mi>D</mi></munder></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_iint_with_sub_sup(self):
        """iint_a^b should use munderover (large operator)."""
        res = convert("iint_a^b")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><munderover><mo>∬</mo><mi>a</mi><mi>b</mi></munderover></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_iiint_with_sub_sup(self):
        """iiint_a^b should use munderover (large operator)."""
        res = convert("iiint_a^b")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><munderover><mo>∭</mo><mi>a</mi><mi>b</mi></munderover></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_iint_in_expression(self):
        res = convert("iint x dx")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∬</mo><mi>x</mi><mi>dx</mi></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_iiint_in_expression(self):
        res = convert("iiint f dV")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∭</mo><mi>f</mi><mi>dV</mi></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)


# ── Regression guard ──────────────────────────────────────────────────────────


class TestRegressions:
    """Ensure existing features still work after grammar extension."""

    def test_bmatrix_unchanged(self):
        """[[a,b],[c,d]] (bmatrix) must still produce [ mtable ]."""
        res = convert("[[a,b],[c,d]]")
        expected = (
            '<math xmlns="http://www.w3.org/1998/Math/MathML">'
            "<mrow><mo>[</mo><mtable>"
            "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
            "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
            "</mtable><mo>]</mo></mrow>"
            "</math>"
        )
        assert normalize_xml(res) == normalize_xml(expected)

    def test_grouped_paren_unchanged(self):
        """(a + b) must still be a simple grouped expression."""
        res = convert("(a + b)")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_grouped_brace_unchanged(self):
        """{a} must still be a grouped expression, not a b_matrix."""
        res = convert("{a}")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>{</mo><mi>a</mi><mo>}</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_angle_bracket_unchanged(self):
        res = convert("(:x:)")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⟨</mo><mi>x</mi><mo>⟩</mo></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_invisible_fence_unchanged(self):
        res = convert("{:x:}")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi></mrow></math>'
        assert normalize_xml(res) == normalize_xml(expected)

    def test_existing_operators_unchanged(self):
        """All previously tested operators must continue to work."""
        pairs = [
            ("a -> b", "→"),
            ("a => b", "⇒"),
            ("a <-> b", "↔"),
            ("a <=> b", "⇔"),
            ("a <- b", "←"),
        ]
        for source, char in pairs:
            res = convert(source)
            expected = f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>{char}</mo><mi>b</mi></mrow></math>'
            assert normalize_xml(res) == normalize_xml(expected)

    def test_int_sub_sup(self):
        """int_a^b should still use munderover."""
        res = convert("int_a^b")
        expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><munderover><mo>∫</mo><mi>a</mi><mi>b</mi></munderover></math>'
        assert normalize_xml(res) == normalize_xml(expected)


# ── LRU cache contract ────────────────────────────────────────────────────────


class TestConvertCache:
    """convert() must be memoized; cache_clear() must reset it."""

    def test_cache_hit_returns_identical_result(self):
        convert.cache_clear()
        r1 = convert("x_1^2 + y_1^2")
        r2 = convert("x_1^2 + y_1^2")
        assert r1 == r2

    def test_cache_info_records_hits(self):
        convert.cache_clear()
        convert("alpha + beta")
        convert("alpha + beta")  # hit
        convert("alpha + beta")  # hit
        info = convert.cache_info()
        assert info.hits >= 2
        assert info.misses >= 1

    def test_cache_clear_resets_stats(self):
        convert("gamma")
        convert.cache_clear()
        info = convert.cache_info()
        assert info.hits == 0
        assert info.currsize == 0

    def test_display_block_keyed_separately(self):
        convert.cache_clear()
        r_inline = convert("x", display="inline")
        r_block = convert("x", display="block")
        # Both should be cached but differ in content
        assert r_inline != r_block
        assert convert.cache_info().currsize == 2
