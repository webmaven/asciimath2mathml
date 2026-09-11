"""Tests for Tier 2.1 & 2.2 — Arrow Variants, Turnstiles & Semidirect Products."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    """Normalize XML string for strict equality comparison."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_arrow_aliases_and_variants():
    """Test arrow aliases (rarr, larr, harr) and tail/double-headed variants (>->, ->>, >->>)."""
    assert normalize_xml(convert("a rarr b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>→</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a larr b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>←</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a harr b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>↔</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a >-> b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>↣</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a ->> b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>↠</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a >->> b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>⤖</mo><mi>b</mi></mrow></math>'
    )


def test_turnstiles_and_semidirect():
    """Test turnstiles (|--, |==) and semidirect/bowtie operators (|><, ><|, |><|)."""
    assert normalize_xml(convert("T |-- p")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>T</mi><mo>⊢</mo><mi>p</mi></mrow></math>'
    )
    assert normalize_xml(convert("M |== p")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>M</mi><mo>⊨</mo><mi>p</mi></mrow></math>'
    )
    assert normalize_xml(convert("G |>< H")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>G</mi><mo>⋉</mo><mi>H</mi></mrow></math>'
    )
    assert normalize_xml(convert("G ><| H")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>G</mi><mo>⋊</mo><mi>H</mi></mrow></math>'
    )
    assert normalize_xml(convert("A |><| B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⋈</mo><mi>B</mi></mrow></math>'
    )


def test_geometry_symbols():
    """Test geometry symbols (angle /_, triangle /_\\, frown)."""
    assert normalize_xml(convert("/_ ABC")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∠</mo><mi>ABC</mi></mrow></math>'
    )
    assert normalize_xml(convert("/_\\ ABC")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>△</mo><mi>ABC</mi></mrow></math>'
    )
    assert normalize_xml(convert("frown")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⌢</mo></math>'
    )


def test_token_priority_and_collisions():
    """Verify that composite tokens do not collide with existing prefixes or fences."""
    # Arrow variant priorities: >->> vs >-> vs >- vs ->> vs -> vs >
    assert normalize_xml(convert("a >- b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>≻</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a -> b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>→</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a > b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>&gt;</mo><mi>b</mi></mrow></math>'
    )

    # Semidirect vs diamond vs bar fences
    assert normalize_xml(convert("A >< B")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>⋄</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("|x|")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>|</mo><mi>x</mi><mo>|</mo></mrow></math>'
    )
    assert normalize_xml(convert("||x||")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>∥</mo><mi>x</mi><mo>∥</mo></mrow></math>'
    )

    # Turnstile vs maps-to vs equality
    assert normalize_xml(convert("a |-> b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>↦</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a = b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>=</mo><mi>b</mi></mrow></math>'
    )

    # Geometry vs division / subscript
    assert normalize_xml(convert("a / b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mfrac><mi>a</mi><mi>b</mi></mfrac></math>'
    )
    assert normalize_xml(convert("a_b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msub><mi>a</mi><mi>b</mi></msub></math>'
    )


def test_identifier_preservation():
    """Verify that identifiers starting with new keyword aliases are preserved."""
    assert normalize_xml(convert("rarra")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>rarra</mi></math>'
    )
    assert normalize_xml(convert("larry")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>larry</mi></math>'
    )
    assert normalize_xml(convert("harrow")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>harrow</mi></math>'
    )
    assert normalize_xml(convert("frowning")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>frowning</mi></math>'
    )
