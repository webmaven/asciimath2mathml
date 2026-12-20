"""Unit tests for asciimath2mathml conversion."""

import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    """Removes semantic whitespace spacing to ensure stable string comparisons."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_inline_basic_tokens():
    """Simple variables and integer bounds."""
    res = convert("x + 42")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>+</mo><mn>42</mn></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_script_hierarchies():
    """Dual script nesting validation."""
    res = convert("x_1^2")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><msubsup><mi>x</mi><mn>1</mn><mn>2</mn></msubsup></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_fractional_division_bounds():
    """Explicit fraction formatting."""
    res = convert("(a + b) / c")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac>"
        "<mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow>"
        "<mi>c</mi>"
        "</mfrac>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_unary_radical_roots():
    """Square root formatting logic."""
    res = convert("sqrt(x)")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<msqrt><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></msqrt>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_display_block_wrapping():
    """Style flags for independent blocks."""
    res = convert("x", display="block")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML" display="block">'
        '<mstyle displaystyle="true"><mi>x</mi></mstyle></math>'
    )
    assert normalize_xml(res) == normalize_xml(expected)
    assert res.startswith('<math xmlns="http://www.w3.org/1998/Math/MathML" display="block">')

    # Non-strict fallback <mtext> element also preserves display="block" on root <math>
    fallback = convert("x + [broken syntax", display="block")
    expected_fallback = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML" display="block">'
        "<mtext>x + [broken syntax</mtext></math>"
    )
    assert normalize_xml(fallback) == normalize_xml(expected_fallback)


def test_defensive_fallback_protocol():
    """Fallback output for malformed strings."""
    res = convert("x + [broken syntax")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mtext>x + [broken syntax</mtext></math>'
    )
    assert normalize_xml(res) == normalize_xml(expected)

    # Verify fallback does not double-escape special XML characters
    res_special = convert("x & < > [broken syntax")
    expected_special = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mtext>x &amp; &lt; &gt; [broken syntax</mtext>"
        "</math>"
    )
    assert normalize_xml(res_special) == normalize_xml(expected_special)


def test_simple_identifier():
    """Simple variable conversion."""
    res = convert("x")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>x</mi></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_number():
    """Number conversion."""
    res = convert("42")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mn>42</mn></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_simple_superscript():
    """Superscript conversion."""
    res = convert("x^2")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msup><mi>x</mi><mn>2</mn></msup></math>'
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_simple_subscript():
    """Subscript conversion."""
    res = convert("x_1")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><msub><mi>x</mi><mn>1</mn></msub></math>'
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_sum_operator():
    """Sum with limits."""
    res = convert("sum_(i=1)^n i")
    # AsciiMath preserves grouping parentheses in the lower limit
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<munderover><mo>∑</mo><mrow><mo>(</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mo>)</mo></mrow><mi>n</mi></munderover>"
        "<mi>i</mi>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_integral_operator():
    """Integral with limits."""
    res = convert("int_0^1 x dx")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<munderover><mo>∫</mo><mn>0</mn><mn>1</mn></munderover>"
        "<mi>x</mi><mi>dx</mi>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_limit_operator():
    """Limit notation."""
    res = convert("lim_(x->0) (sinx)/x")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mfrac>"
        "<munder><mo>lim</mo><mrow><mo>(</mo><mrow><mi>x</mi><mo>→</mo><mn>0</mn></mrow><mo>)</mo></mrow></munder>"
        "<mi>x</mi>"
        "</mfrac>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_trig_functions():
    """Trigonometric functions."""
    res = convert("sin(x) + cos(y)")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><mo>sin</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>cos</mo><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_log_functions():
    """Logarithmic functions."""
    res = convert("log(x) + ln(y)")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><mo>log</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>ln</mo><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_matrix_notation():
    """Matrix notation using [[row], [row]] syntax."""
    res = convert("[[a,b],[c,d]]")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mo>[</mo>"
        "<mtable>"
        "<mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr>"
        "<mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr>"
        "</mtable>"
        "<mo>]</mo>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_special_symbols():
    """Special mathematical symbols like infinity."""
    res = convert("x -> oo")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>→</mo><mo>∞</mo></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_additional_trig_functions():
    """Additional trigonometric functions (cot, sec, csc)."""
    res = convert("cot(x) + sec(y) + csc(z)")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><mo>cot</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>sec</mo><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>csc</mo><mrow><mo>(</mo><mi>z</mi><mo>)</mo></mrow></mrow>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_arc_trig_functions():
    """Inverse trigonometric functions (arcsin, arccos, arctan)."""
    res = convert("arcsin(x) + arccos(y) + arctan(z)")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><mo>arcsin</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>arccos</mo><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>arctan</mo><mrow><mo>(</mo><mi>z</mi><mo>)</mo></mrow></mrow>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_hyperbolic_functions():
    """Hyperbolic trigonometric functions (sinh, cosh, tanh, coth)."""
    res = convert("sinh(x) + cosh(y) + tanh(z) + coth(w)")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mrow><mo>sinh</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>cosh</mo><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>tanh</mo><mrow><mo>(</mo><mi>z</mi><mo>)</mo></mrow></mrow>"
        "<mo>+</mo>"
        "<mrow><mo>coth</mo><mrow><mo>(</mo><mi>w</mi><mo>)</mo></mrow></mrow>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_more_operators():
    """Additional mathematical operators (times, divide, approx, equiv)."""
    res = convert("a xx b -: c ~~ d -= e")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mi>a</mi><mo>×</mo><mi>b</mi><mo>÷</mo><mi>c</mi><mo>≈</mo><mi>d</mi><mo>≡</mo><mi>e</mi>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_plus_minus():
    """Plus-minus and minus-plus operators."""
    res = convert("x +- y")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>±</mo><mi>y</mi></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)


def test_arrows():
    """Arrow operators (left, right, maps-to, up, down)."""
    res = convert("a <- b -> c |-> d <-> e <=> f")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mi>a</mi><mo>←</mo><mi>b</mi><mo>→</mo><mi>c</mi><mo>↦</mo><mi>d</mi><mo>↔</mo><mi>e</mi><mo>⇔</mo><mi>f</mi>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_logic_operators():
    """Logic operators (and, or, not, forall, exists)."""
    res = convert("A and B or not C")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mi>A</mi><mo>∧</mo><mi>B</mi><mo>∨</mo><mo>¬</mo><mi>C</mi>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)


def test_quantifiers():
    """Quantifiers (forall, exists)."""
    res = convert("AA x : P(x) and EE y : Q(y)")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<mo>∀</mo><mi>x</mi><mo>:</mo><mi>P</mi><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow><mo>∧</mo><mo>∃</mo><mi>y</mi><mo>:</mo><mi>Q</mi><mrow><mo>(</mo><mi>y</mi><mo>)</mo></mrow>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)
