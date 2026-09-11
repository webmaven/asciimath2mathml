"""Tests for Tier 1.4 Standard TeX Command Aliases."""

import xml.etree.ElementTree as ET
import pytest
from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    """Normalize XML string for strict equality comparison."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_arithmetic_aliases():
    assert normalize_xml(convert("a times b")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>a</mi><mo>×</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a div b")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>a</mi><mo>÷</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("pm x")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mo>±</mo><mi>x</mi></mrow></math>'
    )
    assert normalize_xml(convert("a ne b")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>a</mi><mo>≠</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a le b")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>a</mi><mo>≤</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a ge b")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>a</mi><mo>≥</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a lt b")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>a</mi><mo>&lt;</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("a gt b")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>a</mi><mo>&gt;</mo><mi>b</mi></mrow></math>'
    )


def test_calculus_aliases():
    assert normalize_xml(convert("infty")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mo>∞</mo></math>'
    )
    assert normalize_xml(convert("partial")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mo>∂</mo></math>'
    )
    assert normalize_xml(convert("nabla")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mo>∇</mo></math>'
    )


def test_logic_aliases():
    assert normalize_xml(convert("forall x")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mo>∀</mo><mi>x</mi></mrow></math>'
    )
    assert normalize_xml(convert("exists y")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mo>∃</mo><mi>y</mi></mrow></math>'
    )
    assert normalize_xml(convert("neg P")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mo>¬</mo><mi>P</mi></mrow></math>'
    )
    assert normalize_xml(convert("P implies Q")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>P</mi><mo>⇒</mo><mi>Q</mi></mrow></math>'
    )
    assert normalize_xml(convert("P iff Q")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>P</mi><mo>⇔</mo><mi>Q</mi></mrow></math>'
    )
    assert normalize_xml(convert("therefore")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mo>∴</mo></math>'
    )
    assert normalize_xml(convert("because")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mo>∵</mo></math>'
    )


def test_set_aliases():
    assert normalize_xml(convert("A subset B")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>A</mi><mo>⊂</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A supset B")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>A</mi><mo>⊃</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A subseteq B")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>A</mi><mo>⊆</mo><mi>B</mi></mrow></math>'
    )
    assert normalize_xml(convert("A supseteq B")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mrow><mi>A</mi><mo>⊇</mo><mi>B</mi></mrow></math>'
    )


def test_identifier_preservation_with_tex_aliases():
    """Ensure identifier prefixes matching TeX alias keywords are not corrupted."""
    assert normalize_xml(convert("timesx")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>timesx</mi></math>'
    )
    assert normalize_xml(convert("dividend")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>dividend</mi></math>'
    )
    assert normalize_xml(convert("pma")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>pma</mi></math>'
    )
    assert normalize_xml(convert("new")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>new</mi></math>'
    )
    assert normalize_xml(convert("letter")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>letter</mi></math>'
    )
    assert normalize_xml(convert("get")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>get</mi></math>'
    )
    assert normalize_xml(convert("ltr")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>ltr</mi></math>'
    )
    assert normalize_xml(convert("gtk")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>gtk</mi></math>'
    )
    assert normalize_xml(convert("partialx")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>partialx</mi></math>'
    )
    assert normalize_xml(convert("nablax")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>nablax</mi></math>'
    )
    assert normalize_xml(convert("forallx")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>forallx</mi></math>'
    )
    assert normalize_xml(convert("existsx")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>existsx</mi></math>'
    )
    assert normalize_xml(convert("negate")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>negate</mi></math>'
    )
    assert normalize_xml(convert("subsetx")) == normalize_xml(
        '<math xmlns="http://www.w3.org"><mi>subsetx</mi></math>'
    )
