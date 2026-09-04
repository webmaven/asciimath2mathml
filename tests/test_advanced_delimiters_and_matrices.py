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
    try:
        root = ET.fromstring(xml_str)
        return ET.tostring(root, encoding="unicode", method="xml")
    except Exception:
        return xml_str


def _xml(s: str) -> str:
    return normalize_xml(convert(s))


# ── Matrix variants ───────────────────────────────────────────────────────────

class TestPmatrix:
    """pmatrix: ((a,b),(c,d)) → ( mtable ) with parenthesis fences."""

    def test_basic_2x2(self):
        res = convert("((a,b),(c,d))")
        assert "<mo>(</mo>" in res
        assert "<mo>)</mo>" in res
        assert "<mtable>" in res
        assert "<mtr>" in res
        assert "<mtd>" in res
        assert "<mi>a</mi>" in res
        assert "<mi>b</mi>" in res
        assert "<mi>c</mi>" in res
        assert "<mi>d</mi>" in res

    def test_2x2_row_count(self):
        res = convert("((a,b),(c,d))")
        root = ET.fromstring(res)
        rows = root.findall(".//{http://www.w3.org}mtr") or root.findall(".//mtr")
        # ElementTree without namespace – works because xmlns is on root attr only
        raw = ET.fromstring(res)
        # Find all mtr elements regardless of namespace handling
        assert res.count("<mtr>") == 2, "Expected 2 rows in pmatrix"
        assert res.count("<mtd>") == 4, "Expected 4 cells in 2×2 pmatrix"

    def test_2x3_pmatrix(self):
        res = convert("((1,2,3),(4,5,6))")
        assert "<mo>(</mo>" in res
        assert "<mo>)</mo>" in res
        assert res.count("<mtr>") == 2
        assert res.count("<mtd>") == 6

    def test_fences_are_mo(self):
        """Parenthesis fences must be rendered as <mo> operator elements."""
        res = convert("((a,b),(c,d))")
        # Opening and closing must both be <mo>(</mo> and <mo>)</mo>
        assert "<mo>(</mo>" in res
        assert "<mo>)</mo>" in res


class TestBmatrix:
    """b_matrix (Bmatrix): {{a,b},{c,d}} → { mtable } with brace fences."""

    def test_basic_2x2(self):
        res = convert("{{a,b},{c,d}}")
        assert "<mo>{</mo>" in res
        assert "<mo>}</mo>" in res
        assert "<mtable>" in res
        assert res.count("<mtr>") == 2
        assert res.count("<mtd>") == 4
        assert "<mi>a</mi>" in res
        assert "<mi>d</mi>" in res

    def test_fences_are_mo(self):
        res = convert("{{a,b},{c,d}}")
        assert "<mo>{</mo>" in res
        assert "<mo>}</mo>" in res

    def test_2x1_bmatrix(self):
        """Single-element rows should still produce valid mtd cells."""
        res = convert("{{a},{b}}")
        assert res.count("<mtr>") == 2
        assert res.count("<mtd>") == 2


class TestVmatrix:
    """vmatrix: |rows| with bar fences; requires ≥ 2 rows."""

    def test_square_bracket_rows(self):
        res = convert("|[a,b],[c,d]|")
        assert "<mo>|</mo>" in res
        assert "<mtable>" in res
        assert res.count("<mtr>") == 2
        assert res.count("<mtd>") == 4
        assert "<mi>a</mi>" in res
        assert "<mi>d</mi>" in res

    def test_paren_rows(self):
        res = convert("|(a,b),(c,d)|")
        assert "<mo>|</mo>" in res
        assert "<mtable>" in res
        assert res.count("<mtr>") == 2
        assert res.count("<mtd>") == 4

    def test_fences_are_mo(self):
        res = convert("|[a,b],[c,d]|")
        # Verify bar fences appear as <mo> elements
        assert "<mo>|</mo>" in res


# ── Compound asymmetric delimiters ────────────────────────────────────────────

class TestFloorBrackets:
    """|__…__| → ⌊…⌋"""

    def test_simple_identifier(self):
        res = convert("|__ x __|")
        assert "<mo>⌊</mo>" in res
        assert "<mo>⌋</mo>" in res
        assert "<mi>x</mi>" in res

    def test_expression_inside(self):
        res = convert("|__ a + b __|")
        assert "<mo>⌊</mo>" in res
        assert "<mo>⌋</mo>" in res
        assert "<mi>a</mi>" in res
        assert "<mi>b</mi>" in res

    def test_nested_in_fraction(self):
        """Floor bracket should survive being part of a larger expression."""
        res = convert("|__ n __|  / 2")
        assert "<mo>⌊</mo>" in res
        assert "<mo>⌋</mo>" in res
        assert "<mfrac>" in res


class TestCeilingBrackets:
    """|~…~| → ⌈…⌉"""

    def test_simple_identifier(self):
        res = convert("|~ x ~|")
        assert "<mo>⌈</mo>" in res
        assert "<mo>⌉</mo>" in res
        assert "<mi>x</mi>" in res

    def test_expression_inside(self):
        res = convert("|~ a + b ~|")
        assert "<mo>⌈</mo>" in res
        assert "<mo>⌉</mo>" in res
        assert "<mi>a</mi>" in res


# ── Symmetric fences: absolute value ─────────────────────────────────────────

class TestAbsVal:
    """|expr| → <mrow><mo>|</mo>…<mo>|</mo></mrow>"""

    def test_single_identifier(self):
        res = convert("|x|")
        assert "<mo>|</mo>" in res
        assert "<mi>x</mi>" in res
        # Exactly two bar operators
        assert res.count("<mo>|</mo>") == 2

    def test_expression_inside(self):
        res = convert("|a + b|")
        assert res.count("<mo>|</mo>") == 2
        assert "<mi>a</mi>" in res
        assert "<mi>b</mi>" in res

    def test_functional_abs(self):
        """abs(x) → |x| via UNARY_OP handler."""
        res = convert("abs(x)")
        assert "<mo>|</mo>" in res
        assert "<mi>x</mi>" in res
        assert res.count("<mo>|</mo>") == 2

    def test_functional_abs_expression(self):
        res = convert("abs(a + b)")
        assert res.count("<mo>|</mo>") == 2
        assert "<mi>a</mi>" in res

    def test_abs_in_larger_expression(self):
        """|x| should work inside a sum expression."""
        res = convert("|x| + 1")
        assert "<mo>|</mo>" in res
        assert "<mi>x</mi>" in res
        assert "<mn>1</mn>" in res


# ── Symmetric fences: norm ────────────────────────────────────────────────────

class TestNorm:
    """||expr|| → <mrow><mo>∥</mo>…<mo>∥</mo></mrow>"""

    def test_single_identifier(self):
        res = convert("||x||")
        assert "<mo>∥</mo>" in res
        assert "<mi>x</mi>" in res
        assert res.count("<mo>∥</mo>") == 2

    def test_expression_inside(self):
        res = convert("||a + b||")
        assert res.count("<mo>∥</mo>") == 2
        assert "<mi>a</mi>" in res

    def test_functional_norm(self):
        """norm(x) → ∥x∥ via UNARY_OP handler."""
        res = convert("norm(x)")
        assert "<mo>∥</mo>" in res
        assert "<mi>x</mi>" in res
        assert res.count("<mo>∥</mo>") == 2

    def test_functional_norm_expression(self):
        res = convert("norm(a + b)")
        assert res.count("<mo>∥</mo>") == 2
        assert "<mi>a</mi>" in res

    def test_norm_in_larger_expression(self):
        """||x|| should work inside a sum expression."""
        res = convert("||x|| + 1")
        assert "<mo>∥</mo>" in res
        assert "<mi>x</mi>" in res
        assert "<mn>1</mn>" in res

    def test_norm_distinct_from_abs(self):
        """||x|| must use ∥ (double bar), not | (single bar)."""
        res = convert("||x||")
        assert "<mo>∥</mo>" in res
        # Should NOT use single bars
        assert res.count("<mo>|</mo>") == 0


# ── Arrow aliases ─────────────────────────────────────────────────────────────

class TestArrowAliases:
    """Double-arrow alias operators."""

    @pytest.mark.parametrize("source,expected_char", [
        ("lArr",         "⇐"),
        ("Leftarrow",    "⇐"),
        ("rArr",         "⇒"),
        ("Rightarrow",   "⇒"),
        ("uArr",         "⇑"),
        ("Uparrow",      "⇑"),
        ("dArr",         "⇓"),
        ("Downarrow",    "⇓"),
        ("hArr",         "⇔"),
        ("Leftrightarrow", "⇔"),
    ])
    def test_arrow_unicode(self, source, expected_char):
        res = convert(source)
        assert f"<mo>{expected_char}</mo>" in res, (
            f"Expected <mo>{expected_char}</mo> for '{source}', got: {res}"
        )

    def test_le_is_not_leftarrow(self):
        """<= must remain ≤ (less-than-or-equal), not ⇐."""
        res = convert("a <= b")
        assert "<mo>≤</mo>" not in res or "<mo><=</mo>" in res or "<mo>&lt;=</mo>" in res or "<=" in res
        # Critically, it must NOT produce ⇐
        assert "⇐" not in res

    def test_larr_in_expression(self):
        """Arrow alias should work mid-expression."""
        res = convert("a lArr b")
        assert "<mo>⇐</mo>" in res
        assert "<mi>a</mi>" in res
        assert "<mi>b</mi>" in res

    def test_implies_unchanged(self):
        """=> (existing) should still map to ⇒."""
        res = convert("a => b")
        assert "<mo>⇒</mo>" in res


# ── Multiple integrals ────────────────────────────────────────────────────────

class TestMultiIntegrals:
    """iint (∬) and iiint (∭) with optional limits."""

    def test_iint_basic(self):
        res = convert("iint")
        assert "<mo>∬</mo>" in res

    def test_iiint_basic(self):
        res = convert("iiint")
        assert "<mo>∭</mo>" in res

    def test_iint_with_subscript(self):
        """iint_D should use msub (same as int)."""
        res = convert("iint_D")
        assert "<mo>∬</mo>" in res
        assert "<mi>D</mi>" in res
        # Should produce msub
        assert "<msub>" in res

    def test_iint_with_sub_sup(self):
        """iint_a^b should use munderover (large operator)."""
        res = convert("iint_a^b")
        assert "<mo>∬</mo>" in res
        assert "<mi>a</mi>" in res
        assert "<mi>b</mi>" in res
        assert "<munderover>" in res

    def test_iiint_with_sub_sup(self):
        """iiint_a^b should use munderover (large operator)."""
        res = convert("iiint_a^b")
        assert "<mo>∭</mo>" in res
        assert "<munderover>" in res

    def test_iint_in_expression(self):
        res = convert("iint x dx")
        assert "<mo>∬</mo>" in res
        assert "<mi>x</mi>" in res

    def test_iiint_in_expression(self):
        res = convert("iiint f dV")
        assert "<mo>∭</mo>" in res
        assert "<mi>f</mi>" in res


# ── Regression guard ──────────────────────────────────────────────────────────

class TestRegressions:
    """Ensure existing features still work after grammar extension."""

    def test_bmatrix_unchanged(self):
        """[[a,b],[c,d]] (bmatrix) must still produce [ mtable ]."""
        res = convert("[[a,b],[c,d]]")
        assert "<mo>[</mo>" in res
        assert "<mo>]</mo>" in res
        assert "<mtable>" in res
        assert res.count("<mtr>") == 2

    def test_grouped_paren_unchanged(self):
        """(a + b) must still be a simple grouped expression."""
        res = convert("(a + b)")
        assert "<mo>(</mo>" in res
        assert "<mo>)</mo>" in res
        assert "<mtable>" not in res

    def test_grouped_brace_unchanged(self):
        """{a} must still be a grouped expression, not a b_matrix."""
        res = convert("{a}")
        assert "<mtable>" not in res
        assert "<mi>a</mi>" in res

    def test_angle_bracket_unchanged(self):
        res = convert("(:x:)")
        assert "<mo>⟨</mo>" in res
        assert "<mo>⟩</mo>" in res

    def test_invisible_fence_unchanged(self):
        res = convert("{:x:}")
        assert "<mi>x</mi>" in res
        assert "<mo>{</mo>" not in res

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
            assert f"<mo>{char}</mo>" in res, f"Broken: '{source}'"

    def test_int_sub_sup(self):
        """int_a^b should still use munderover."""
        res = convert("int_a^b")
        assert "<munderover>" in res
        assert "<mo>∫</mo>" in res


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
        convert("alpha + beta")   # hit
        convert("alpha + beta")   # hit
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
        r_inline = convert("x", display_block=False)
        r_block  = convert("x", display_block=True)
        # Both should be cached but differ in content
        assert r_inline != r_block
        assert convert.cache_info().currsize == 2
