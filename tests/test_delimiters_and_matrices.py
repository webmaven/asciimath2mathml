"""Tests for grouping delimiters, symmetric/compound fences, and matrix notations."""

from __future__ import annotations

import xml.etree.ElementTree as ET

from asciimath2mathml import convert, convert_to_element


def normalize_xml(xml_str: str) -> str:
    """Round-trip through ElementTree to normalize XML string comparisons."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


# ── Matrices (`pmatrix`, `bmatrix`, `Bmatrix`, `vmatrix`, piecewise) ─────────


def test_pmatrix_variants() -> None:
    res_2x2 = convert("((a,b),(c,d))")
    expected_2x2 = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>(</mo><mtable>"
        "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
        "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
        "</mtable><mo>)</mo></mrow>"
        "</math>"
    )
    assert normalize_xml(res_2x2) == normalize_xml(expected_2x2)

    res_2x3 = convert("((1,2,3),(4,5,6))")
    expected_2x3 = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>(</mo><mtable>"
        "<mtr><mtd><mn>1</mn></mtd><mtd><mn>2</mn></mtd><mtd><mn>3</mn></mtd></mtr>"
        "<mtr><mtd><mn>4</mn></mtd><mtd><mn>5</mn></mtd><mtd><mn>6</mn></mtd></mtr>"
        "</mtable><mo>)</mo></mrow>"
        "</math>"
    )
    assert normalize_xml(res_2x3) == normalize_xml(expected_2x3)


def test_bmatrix_single_row_and_multi_row() -> None:
    single = convert_to_element("[[a, b]]", strict=True)
    mtable_s = single.find(".//mtable")
    assert mtable_s is not None
    assert len(mtable_s.findall("mtr")) == 1
    assert len(mtable_s.findall("mtr/mtd")) == 2

    res_multi = convert("[[a,b],[c,d]]")
    expected_multi = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>[</mo><mtable>"
        "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
        "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
        "</mtable><mo>]</mo></mrow>"
        "</math>"
    )
    assert normalize_xml(res_multi) == normalize_xml(expected_multi)


def test_brace_matrix_variants() -> None:
    res_2x2 = convert("{{a,b},{c,d}}")
    expected_2x2 = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>{</mo><mtable>"
        "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
        "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
        "</mtable><mo>}</mo></mrow>"
        "</math>"
    )
    assert normalize_xml(res_2x2) == normalize_xml(expected_2x2)

    res_2x1 = convert("{{a},{b}}")
    expected_2x1 = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>{</mo><mtable>"
        "<mtr><mtd><mi>a</mi></mtd></mtr>"
        "<mtr><mtd><mi>b</mi></mtd></mtr>"
        "</mtable><mo>}</mo></mrow>"
        "</math>"
    )
    assert normalize_xml(res_2x1) == normalize_xml(expected_2x1)


def test_vmatrix_determinant_fences() -> None:
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>|</mo><mtable>"
        "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
        "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
        "</mtable><mo>|</mo></mrow>"
        "</math>"
    )
    assert normalize_xml(convert("|[a,b],[c,d]|")) == normalize_xml(expected)
    assert normalize_xml(convert("|(a,b),(c,d)|")) == normalize_xml(expected)


def test_piecewise_cases_asymmetric_matrix() -> None:
    root = convert_to_element('f(x) = {(1, "if " x >= 0), (0, "otherwise"):}', strict=True)
    mtable = root.find(".//mtable")
    assert mtable is not None
    assert len(mtable.findall("mtr")) == 2
    assert len(mtable.findall("mtr/mtd")) == 4


# ── Grouping brackets, floor/ceiling, abs, norm, angle & invisible fences ────


def test_grouped_parens_braces_angle_and_invisible_fences() -> None:
    assert normalize_xml(convert("(a + b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow></math>'
    )
    assert normalize_xml(convert("{a}")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>{</mo><mi>a</mi><mo>}</mo></mrow></math>'
    )
    assert normalize_xml(convert("(:x:)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⟨</mo><mi>x</mi><mo>⟩</mo></mrow></math>'
    )
    assert normalize_xml(convert("{:x:}")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi></mrow></math>'
    )


def test_floor_and_ceiling_delimiters_and_functions() -> None:
    assert normalize_xml(convert("|__ x __|")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌊</mo><mi>x</mi><mo>⌋</mo></mrow></math>'
    )
    assert normalize_xml(convert("floor(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌊</mo><mi>x</mi><mo>⌋</mo></mrow></math>'
    )
    assert normalize_xml(convert("|__ a + b __|")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌊</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>⌋</mo></mrow></math>'
    )
    assert normalize_xml(convert("floor(a + b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌊</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>⌋</mo></mrow></math>'
    )
    assert normalize_xml(convert("|__ n __|  / 2")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac><mrow><mo>⌊</mo><mi>n</mi><mo>⌋</mo></mrow><mn>2</mn></mfrac>"
        "</math>"
    )

    assert normalize_xml(convert("|~ x ~|")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌈</mo><mi>x</mi><mo>⌉</mo></mrow></math>'
    )
    assert normalize_xml(convert("ceil(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌈</mo><mi>x</mi><mo>⌉</mo></mrow></math>'
    )
    assert normalize_xml(convert("|~ a + b ~|")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌈</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>⌉</mo></mrow></math>'
    )
    assert normalize_xml(convert("ceil(a + b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌈</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>⌉</mo></mrow></math>'
    )


def test_abs_and_norm_fences_and_functions() -> None:
    assert normalize_xml(convert("|x|")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>|</mo><mi>x</mi><mo>|</mo></mrow></math>'
    )
    assert normalize_xml(convert("abs(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>|</mo><mi>x</mi><mo>|</mo></mrow></math>'
    )
    assert normalize_xml(convert("|a + b|")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>|</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>|</mo></mrow></math>'
    )
    assert normalize_xml(convert("abs(a + b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>|</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>|</mo></mrow></math>'
    )
    assert normalize_xml(convert("|x| + 1")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mrow><mo>|</mo><mi>x</mi><mo>|</mo></mrow><mo>+</mo><mn>1</mn></mrow></math>'
    )

    assert normalize_xml(convert("||x||")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∥</mo><mi>x</mi><mo>∥</mo></mrow></math>'
    )
    assert normalize_xml(convert("norm(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∥</mo><mi>x</mi><mo>∥</mo></mrow></math>'
    )
    assert normalize_xml(convert("||a + b||")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∥</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>∥</mo></mrow></math>'
    )
    assert normalize_xml(convert("norm(a + b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∥</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>∥</mo></mrow></math>'
    )
    assert normalize_xml(convert("||x|| + 1")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mrow><mo>∥</mo><mi>x</mi><mo>∥</mo></mrow><mo>+</mo><mn>1</mn></mrow></math>'
    )
