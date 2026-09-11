import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_overset_and_underset():
    res1 = convert("overset(a)(b)")
    expected1 = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mrow><mo>(</mo><mi>b</mi><mo>)</mo></mrow><mrow><mo>(</mo><mi>a</mi><mo>)</mo></mrow></mover></math>'
    assert normalize_xml(res1) == normalize_xml(expected1)

    res2 = convert("underset(a)(b)")
    expected2 = '<math xmlns="http://www.w3.org/1998/Math/MathML"><munder><mrow><mo>(</mo><mi>b</mi><mo>)</mo></mrow><mrow><mo>(</mo><mi>a</mi><mo>)</mo></mrow></munder></math>'
    assert normalize_xml(res2) == normalize_xml(expected2)


def test_braces_and_arcs():
    res_u = convert("ubrace(a + b)")
    expected_u = '<math xmlns="http://www.w3.org/1998/Math/MathML"><munder><mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow><mo>⏟</mo></munder></math>'
    assert normalize_xml(res_u) == normalize_xml(expected_u)

    res_ubrace_alias = convert("underbrace(a + b)")
    assert normalize_xml(res_ubrace_alias) == normalize_xml(expected_u)

    res_o = convert("obrace(a + b)")
    expected_o = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow><mo>⏞</mo></mover></math>'
    assert normalize_xml(res_o) == normalize_xml(expected_o)

    res_obrace_alias = convert("overbrace(a + b)")
    assert normalize_xml(res_obrace_alias) == normalize_xml(expected_o)

    res_arc = convert("overarc(AB)")
    expected_arc = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mover><mrow><mo>(</mo><mi>AB</mi><mo>)</mo></mrow><mo>⌒</mo></mover></math>'
    assert normalize_xml(res_arc) == normalize_xml(expected_arc)


def test_cancel_and_color():
    res_cancel = convert("cancel(x + 1)")
    expected_cancel = '<math xmlns="http://www.w3.org/1998/Math/MathML"><menclose notation="updiagonalstrike"><mrow><mo>(</mo><mrow><mi>x</mi><mo>+</mo><mn>1</mn></mrow><mo>)</mo></mrow></menclose></math>'
    assert normalize_xml(res_cancel) == normalize_xml(expected_cancel)

    res_color = convert("color(red)(x)")
    expected_color = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathcolor="red"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle></math>'
    assert normalize_xml(res_color) == normalize_xml(expected_color)

    res_color_quoted = convert('color("blue")(x)')
    expected_color_quoted = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathcolor="blue"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle></math>'
    assert normalize_xml(res_color_quoted) == normalize_xml(expected_color_quoted)


def test_higher_order_nesting():
    # overset with arrow, cancel with color, etc.
    res_nested = convert("cancel(color(green)(x))")
    expected_nested = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        '<menclose notation="updiagonalstrike">'
        "<mrow><mo>(</mo>"
        '<mstyle mathcolor="green"><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mstyle>'
        "<mo>)</mo></mrow>"
        "</menclose>"
        "</math>"
    )
    assert normalize_xml(res_nested) == normalize_xml(expected_nested)


def test_identifier_preservation():
    assert normalize_xml(convert("colored")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>colored</mi></math>'
    )
    assert normalize_xml(convert("cancellation")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>cancellation</mi></math>'
    )
    assert normalize_xml(convert("oversetting")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>oversetting</mi></math>'
    )
    assert normalize_xml(convert("ubraces")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>ubraces</mi></math>'
    )
