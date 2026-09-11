import xml.etree.ElementTree as ET

from asciimath2mathml import convert


def normalize_xml(xml_str: str) -> str:
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


def test_functional_floor_ceil_bbb():
    assert normalize_xml(convert("floor(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌊</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow><mo>⌋</mo></mrow></math>'
    )
    assert normalize_xml(convert("ceil(x)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌈</mo><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow><mo>⌉</mo></mrow></math>'
    )
    assert normalize_xml(convert("bbb(R)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="double-struck"><mrow><mo>(</mo><mi>R</mi><mo>)</mo></mrow></mstyle></math>'
    )
    assert normalize_xml(convert("floor(a + b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌊</mo><mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow><mo>⌋</mo></mrow></math>'
    )
    assert normalize_xml(convert("ceil(a + b)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mo>⌈</mo><mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow><mo>⌉</mo></mrow></math>'
    )
    assert normalize_xml(convert("bbb(C)")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle mathvariant="double-struck"><mrow><mo>(</mo><mi>C</mi><mo>)</mo></mrow></mstyle></math>'
    )


def test_big_operators():
    assert normalize_xml(convert("nnn")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋂</mo></math>'
    )
    assert normalize_xml(convert("bigcap")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋂</mo></math>'
    )
    assert normalize_xml(convert("uuu")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋃</mo></math>'
    )
    assert normalize_xml(convert("bigcup")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋃</mo></math>'
    )
    assert normalize_xml(convert("^^^")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋀</mo></math>'
    )
    assert normalize_xml(convert("bigwedge")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋀</mo></math>'
    )
    assert normalize_xml(convert("vvv")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋁</mo></math>'
    )
    assert normalize_xml(convert("bigvee")) == normalize_xml(
        '<math xmlns="http://www.w3.org/1998/Math/MathML"><mo>⋁</mo></math>'
    )


def test_big_operators_with_limits():
    res = convert("nnn_(i=1)^n A_i")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<munderover><mo>⋂</mo><mrow><mo>(</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mo>)</mo></mrow><mi>n</mi></munderover>"
        "<msub><mi>A</mi><mi>i</mi></msub>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)

    res = convert("bigcap_(i=1)^n A_i")
    assert normalize_xml(res) == normalize_xml(expected)

    res = convert("uuu_(i=1)^n A_i")
    expected_union = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<munderover><mo>⋃</mo><mrow><mo>(</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mo>)</mo></mrow><mi>n</mi></munderover>"
        "<msub><mi>A</mi><mi>i</mi></msub>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected_union)

    res = convert("bigcup_(i=1)^n A_i")
    assert normalize_xml(res) == normalize_xml(expected_union)

    res = convert("^^^_(i=1)^n A_i")
    expected_wedge = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<munderover><mo>⋀</mo><mrow><mo>(</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mo>)</mo></mrow><mi>n</mi></munderover>"
        "<msub><mi>A</mi><mi>i</mi></msub>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected_wedge)

    res = convert("bigwedge_(i=1)^n A_i")
    assert normalize_xml(res) == normalize_xml(expected_wedge)

    res = convert("vvv_(i=1)^n A_i")
    expected_vee = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<munderover><mo>⋁</mo><mrow><mo>(</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mo>)</mo></mrow><mi>n</mi></munderover>"
        "<msub><mi>A</mi><mi>i</mi></msub>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected_vee)

    res = convert("bigvee_(i=1)^n A_i")
    assert normalize_xml(res) == normalize_xml(expected_vee)


def test_big_operators_subscript_only():
    res = convert("nnn_(i=1) A_i")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<munder><mo>⋂</mo><mrow><mo>(</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mo>)</mo></mrow></munder>"
        "<msub><mi>A</mi><mi>i</mi></msub>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected)

    res = convert("uuu_i A_i")
    expected_union = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<munder><mo>⋃</mo><mi>i</mi></munder>"
        "<msub><mi>A</mi><mi>i</mi></msub>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected_union)

    res = convert("^^^_i A_i")
    expected_wedge = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<munder><mo>⋀</mo><mi>i</mi></munder>"
        "<msub><mi>A</mi><mi>i</mi></msub>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected_wedge)

    res = convert("vvv_i A_i")
    expected_vee = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mrow>"
        "<munder><mo>⋁</mo><mi>i</mi></munder>"
        "<msub><mi>A</mi><mi>i</mi></msub>"
        "</mrow>"
        "</math>"
    )
    assert normalize_xml(res) == normalize_xml(expected_vee)


def test_no_conflicts_with_binary_operators():
    # nn is ∩, nnn is ⋂
    res_binary_nn = convert("A nn B")
    expected_binary_nn = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>∩</mo><mi>B</mi></mrow></math>'
    assert normalize_xml(res_binary_nn) == normalize_xml(expected_binary_nn)

    # uu is ∪, uuu is ⋃
    res_binary_uu = convert("A uu B")
    expected_binary_uu = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>∪</mo><mi>B</mi></mrow></math>'
    assert normalize_xml(res_binary_uu) == normalize_xml(expected_binary_uu)

    # ^^ is ∧, ^^^ is ⋀
    res_binary_wedge = convert("A ^^ B")
    expected_binary_wedge = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>∧</mo><mi>B</mi></mrow></math>'
    assert normalize_xml(res_binary_wedge) == normalize_xml(expected_binary_wedge)

    # vv is ∨, vvv is ⋁
    res_binary_vee = convert("A vv B")
    expected_binary_vee = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>A</mi><mo>∨</mo><mi>B</mi></mrow></math>'
    assert normalize_xml(res_binary_vee) == normalize_xml(expected_binary_vee)
