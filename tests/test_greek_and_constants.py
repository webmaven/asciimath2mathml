"""Tests for the Greek alphabet, blackboard bold sets, constants, ellipses, shapes, and spacing."""

from __future__ import annotations

import xml.etree.ElementTree as ET

import pytest

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    """Round-trip through ElementTree to normalize XML string comparisons."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


# ── Standard Greek alphabet & variants ───────────────────────────────────────


@pytest.mark.parametrize(
    ("name", "glyph"),
    [
        ("alpha", "α"),
        ("beta", "β"),
        ("gamma", "γ"),
        ("delta", "δ"),
        ("epsilon", "ε"),
        ("varepsilon", "ɛ"),
        ("zeta", "ζ"),
        ("eta", "η"),
        ("theta", "θ"),
        ("vartheta", "ϑ"),
        ("iota", "ι"),
        ("kappa", "κ"),
        ("lambda", "λ"),
        ("mu", "μ"),
        ("nu", "ν"),
        ("xi", "ξ"),
        ("pi", "π"),
        ("rho", "ρ"),
        ("sigma", "σ"),
        ("tau", "τ"),
        ("upsilon", "υ"),
        ("phi", "φ"),
        ("varphi", "ϕ"),
        ("chi", "χ"),
        ("psi", "ψ"),
        ("omega", "ω"),
        ("Gamma", "Γ"),
        ("Delta", "Δ"),
        ("Theta", "Θ"),
        ("Lambda", "Λ"),
        ("Xi", "Ξ"),
        ("Pi", "Π"),
        ("Sigma", "Σ"),
        ("Phi", "Φ"),
        ("Psi", "Ψ"),
        ("Omega", "Ω"),
    ],
)
def test_greek_letters_and_variants_emit_unicode(name: str, glyph: str) -> None:
    assert normalize_xml(convert(name)) == normalize_xml(
        f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>{glyph}</mi></math>'
    )
    assert normalize_xml(convert(f"{name}x")) == normalize_xml(
        f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>{name}x</mi></math>'
    )


def test_greek_variants_in_expressions() -> None:
    assert normalize_xml(convert("varepsilon > 0")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>ɛ</mi><mo>&gt;</mo><mn>0</mn></mrow></math>'
    )


# ── Blackboard bold number sets ──────────────────────────────────────────────


def test_blackboard_bold_number_sets() -> None:
    for code, glyph in (("CC", "ℂ"), ("NN", "ℕ"), ("QQ", "ℚ"), ("RR", "ℝ"), ("ZZ", "ℤ")):
        assert normalize_xml(convert(code)) == normalize_xml(
            f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>{glyph}</mi></math>'
        )
        assert normalize_xml(convert(f"x in {code}")) == normalize_xml(
            f'<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>∈</mo><mi>{glyph}</mi></mrow></math>'
        )
    assert normalize_xml(convert("RRn")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>RRn</mi></math>'
    )


# ── Constants, ellipses, shapes & spacing ────────────────────────────────────


def test_calculus_and_physical_constants() -> None:
    assert normalize_xml(convert("del")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∂</mo></math>'
    )
    assert normalize_xml(convert("partial")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∂</mo></math>'
    )
    assert normalize_xml(convert("grad")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∇</mo></math>'
    )
    assert normalize_xml(convert("nabla")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∇</mo></math>'
    )
    assert normalize_xml(convert("oo")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∞</mo></math>'
    )
    assert normalize_xml(convert("infty")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∞</mo></math>'
    )
    assert normalize_xml(convert("x -> oo")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>→</mo><mo>∞</mo></mrow></math>'
    )
    assert normalize_xml(convert("aleph")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>ℵ</mo></math>'
    )
    assert normalize_xml(convert("aleph_0")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msub><mo>ℵ</mo><mn>0</mn></msub></math>'
    )
    assert normalize_xml(convert("hbar + dag + ddag")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow><mo>ℏ</mo><mo>+</mo><mo>†</mo><mo>+</mo><mo>‡</mo></mrow>"
        "</math>"
    )


def test_ellipses_shapes_emptyset_and_spacing() -> None:
    assert normalize_xml(convert("cdots")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋯</mo></math>'
    )
    assert normalize_xml(convert("vdots")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋮</mo></math>'
    )
    assert normalize_xml(convert("ddots")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋱</mo></math>'
    )
    assert normalize_xml(convert("a + cdots + b")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>a</mi><mo>+</mo><mo>⋯</mo><mo>+</mo><mi>b</mi></mrow></math>'
    )
    assert normalize_xml(convert("diamond")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>◇</mo></math>'
    )
    assert normalize_xml(convert("square")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>□</mo></math>'
    )
    assert normalize_xml(convert("squarex")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>squarex</mi></math>'
    )
    assert normalize_xml(convert("O/")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>∅</mo></math>'
    )
    assert normalize_xml(convert("A nn B = O/")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>∩</mo><mi>B</mi><mo>=</mo><mo>∅</mo></mrow></math>'
    )
    assert normalize_xml(convert("O / 2")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mfrac><mi>O</mi><mn>2</mn></mfrac></math>'
    )
    assert '<mspace width="1em"' in convert("a quad b")
    assert '<mspace width="2em"' in convert("a qquad b")
