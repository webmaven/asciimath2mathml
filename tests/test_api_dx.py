"""Tests for Core API & DX enhancements."""

import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

import asciimath2mathml
from asciimath2mathml import (
    AsciiMathError,
    AsciiMathSyntaxError,
    MathMLResult,
    clear_cache,
    configure_cache,
    convert,
    convert_to_element,
    get_cache_info,
)


def test_convert_to_element_returns_math_element():
    elem = convert_to_element("x")
    assert isinstance(elem, ET.Element)
    assert elem.tag == "math"


def test_convert_to_element_xmlns_attribute():
    elem = convert_to_element("x")
    assert elem.attrib.get("xmlns") == "http://www.w3.org/1998/Math/MathML"


def test_convert_to_element_xmlns_none():
    elem = convert_to_element("x", xmlns=None)
    assert "xmlns" not in elem.attrib


def test_convert_to_element_xmlns_explicit_default():
    elem = convert_to_element("x", xmlns="http://www.w3.org/1998/Math/MathML")
    assert elem.attrib.get("xmlns") == "http://www.w3.org/1998/Math/MathML"


def test_convert_to_element_xmlns_empty():
    elem = convert_to_element("x", xmlns="")
    assert "xmlns" not in elem.attrib


def test_convert_to_element_xmlns_fallback():
    elem = convert_to_element("(", strict=False, xmlns=None)
    assert "xmlns" not in elem.attrib


def test_convert_to_element_display_block():
    elem = convert_to_element("x", display="block")
    mstyle = elem.find("mstyle")
    assert mstyle is not None
    assert mstyle.attrib.get("displaystyle") == "true"


def test_convert_to_element_display_inline():
    elem = convert_to_element("x", display="inline")
    assert elem.find("mstyle") is None


def test_convert_to_element_display_block_rejected():
    with pytest.raises(TypeError):
        convert_to_element("x", display_block=True)  # type: ignore[call-arg]


def test_convert_display_block():
    res_block = convert("x", display="block")
    assert '<mstyle displaystyle="true">' in res_block
    res_inline = convert("x", display="inline")
    assert '<mstyle displaystyle="true">' not in res_inline


def test_convert_display_block_rejected():
    with pytest.raises(TypeError):
        convert("x", display_block=True)  # type: ignore[call-arg]


def test_convert_to_element_parent_attachment():
    parent = ET.Element("div")
    elem = convert_to_element("x", parent=parent)
    assert elem.tag == "math"
    assert list(parent) == [elem]
    assert parent[0] is elem


def test_convert_to_element_strict_valid():
    elem = convert_to_element("x + y", strict=True)
    assert isinstance(elem, ET.Element)
    assert elem.tag == "math"


def test_convert_to_element_strict_invalid_raises():
    with pytest.raises(AsciiMathSyntaxError) as excinfo:
        convert_to_element("(", strict=True)
    assert "Invalid AsciiMath syntax" in str(excinfo.value)
    assert "'('" in str(excinfo.value)


def test_asciimath_syntax_error_attributes():
    err_default = AsciiMathSyntaxError("test message")
    assert str(err_default) == "test message"
    assert err_default.line is None
    assert err_default.column is None
    assert err_default.details is None
    assert err_default.token is None

    err_custom = AsciiMathSyntaxError(
        "rich message",
        line=2,
        column=5,
        details="syntax error near token",
        token="*",
    )
    assert str(err_custom) == "rich message"
    assert err_custom.line == 2
    assert err_custom.column == 5
    assert err_custom.details == "syntax error near token"
    assert err_custom.token == "*"


def test_convert_to_element_strict_invalid_rich_diagnostics():
    with pytest.raises(AsciiMathSyntaxError) as excinfo:
        convert_to_element("(", strict=True)
    err = excinfo.value
    assert isinstance(err.line, int)
    assert err.line == 1
    assert isinstance(err.column, int)
    assert err.column == 2
    assert err.details is not None
    assert isinstance(err.details, str)
    assert "line" in str(err).lower()
    assert "col" in str(err).lower()
    assert "'('" in str(err)


def test_convert_to_element_strict_unexpected_character_diagnostics():
    with pytest.raises(AsciiMathSyntaxError) as excinfo:
        convert_to_element(")", strict=True)
    err = excinfo.value
    assert err.line == 1
    assert err.column == 1
    assert err.token == ")"
    assert "line 1, col 1" in str(err)
    assert "')'" in str(err)


def test_convert_to_element_strict_multiline_diagnostics():
    with pytest.raises(AsciiMathSyntaxError) as excinfo:
        convert_to_element("x +\n)", strict=True)
    err = excinfo.value
    assert err.line == 2
    assert err.column == 1
    assert "line 2, col 1" in str(err)


def test_convert_to_element_strict_generic_exception_diagnostics(
    monkeypatch: pytest.MonkeyPatch,
):
    def mock_parse(self: object, text: str) -> object:
        raise RuntimeError("generic parser failure")

    monkeypatch.setattr("lark.Lark.parse", mock_parse)
    with pytest.raises(AsciiMathSyntaxError) as excinfo:
        convert_to_element("x", strict=True)
    err = excinfo.value
    assert err.line is None
    assert err.column is None
    assert err.token is None
    assert err.details == "generic parser failure"
    assert str(err) == "Invalid AsciiMath syntax: 'x'"


def test_convert_to_element_non_strict_invalid_fallback():
    elem = convert_to_element("(", strict=False)
    assert isinstance(elem, ET.Element)
    assert elem.tag == "math"
    mtext = elem.find("mtext")
    assert mtext is not None
    assert mtext.text == "("


def test_convert_to_element_indent():
    elem = convert_to_element("x", indent=2)
    xml_str = ET.tostring(elem, encoding="unicode")
    assert "\n" in xml_str
    assert "  <mi>x</mi>" in xml_str


def test_asciimath_syntax_error_subclass_of_asciimath_error():
    assert issubclass(AsciiMathSyntaxError, AsciiMathError)


def test_asciimath_error_subclass_of_exception():
    assert issubclass(AsciiMathError, Exception)


def test_py_typed_file_exists():
    pkg_dir = Path(asciimath2mathml.__file__).parent
    py_typed = pkg_dir / "py.typed"
    assert py_typed.exists()
    assert py_typed.is_file()


def test_top_level_exports():
    assert hasattr(asciimath2mathml, "convert_to_element")
    assert hasattr(asciimath2mathml, "AsciiMathError")
    assert hasattr(asciimath2mathml, "AsciiMathSyntaxError")
    assert hasattr(asciimath2mathml, "MathMLResult")
    assert hasattr(asciimath2mathml, "clear_cache")
    assert hasattr(asciimath2mathml, "configure_cache")
    assert hasattr(asciimath2mathml, "get_cache_info")
    assert hasattr(asciimath2mathml, "__all__")
    assert "convert_to_element" in asciimath2mathml.__all__
    assert "AsciiMathError" in asciimath2mathml.__all__
    assert "AsciiMathSyntaxError" in asciimath2mathml.__all__
    assert "MathMLResult" in asciimath2mathml.__all__
    assert "clear_cache" in asciimath2mathml.__all__
    assert "configure_cache" in asciimath2mathml.__all__
    assert "get_cache_info" in asciimath2mathml.__all__


def test_top_level_imports():
    assert callable(convert_to_element)
    assert callable(clear_cache)
    assert callable(configure_cache)
    assert callable(get_cache_info)
    assert issubclass(AsciiMathSyntaxError, Exception)
    assert issubclass(AsciiMathError, Exception)
    assert issubclass(MathMLResult, str)


@pytest.fixture(autouse=True)
def _reset_cache():
    """Ensure every test runs with a clean default cache and restores it afterward."""
    yield
    configure_cache(512)
    clear_cache()


def test_get_cache_info_initial_state():
    clear_cache()
    info = get_cache_info()
    assert hasattr(info, "hits")
    assert hasattr(info, "misses")
    assert hasattr(info, "maxsize")
    assert hasattr(info, "currsize")
    assert info.hits == 0
    assert info.misses == 0
    assert info.maxsize == 512
    assert info.currsize == 0


def test_cache_hits_and_misses():
    clear_cache()
    res1 = convert("x")
    info1 = get_cache_info()
    assert info1.hits == 0
    assert info1.misses == 1
    assert info1.currsize == 1

    res2 = convert("x")
    assert res1 == res2
    info2 = get_cache_info()
    assert info2.hits == 1
    assert info2.misses == 1
    assert info2.currsize == 1

    convert("y")
    info3 = get_cache_info()
    assert info3.hits == 1
    assert info3.misses == 2
    assert info3.currsize == 2


def test_clear_cache():
    convert("a + b")
    assert get_cache_info().currsize > 0
    clear_cache()
    info = get_cache_info()
    assert info.currsize == 0
    assert info.hits == 0
    assert info.misses == 0


def test_configure_cache_maxsize():
    configure_cache(maxsize=10)
    info = get_cache_info()
    assert info.maxsize == 10
    assert info.currsize == 0

    for i in range(15):
        convert(f"var_{i}")

    info = get_cache_info()
    assert info.maxsize == 10
    assert info.currsize == 10
    assert info.misses == 15


def test_configure_cache_zero_disables_caching():
    configure_cache(maxsize=0)
    info = get_cache_info()
    assert info.maxsize == 0

    convert("alpha")
    info1 = get_cache_info()
    assert info1.currsize == 0
    assert info1.hits == 0
    assert info1.misses == 1

    convert("alpha")
    info2 = get_cache_info()
    assert info2.currsize == 0
    assert info2.hits == 0
    assert info2.misses == 2


def test_configure_cache_unlimited():
    configure_cache(maxsize=None)
    info = get_cache_info()
    assert info.maxsize is None

    convert("beta")
    assert get_cache_info().currsize == 1


def test_configure_cache_default_reset():
    configure_cache(maxsize=20)
    assert get_cache_info().maxsize == 20
    configure_cache()
    assert get_cache_info().maxsize == 512


def test_convert_cache_clear_and_cache_info_attributes():
    convert.cache_clear()
    info = convert.cache_info()
    assert info.currsize == 0

    convert("gamma")
    assert convert.cache_info().currsize == 1

    convert.cache_clear()
    assert convert.cache_info().currsize == 0


def test_convert_cache_methods_reflect_configure_cache():
    configure_cache(maxsize=42)
    info = convert.cache_info()
    assert info.maxsize == 42
    convert("delta")
    assert convert.cache_info().currsize == 1
    convert.cache_clear()
    assert convert.cache_info().currsize == 0


def test_convert_returns_mathml_result():
    res = convert("x")
    assert isinstance(res, str)
    assert isinstance(res, MathMLResult)


def test_mathml_result_equality_with_element_tostring():
    res = convert("x")
    elem = convert_to_element("x")
    elem_str = ET.tostring(elem, encoding="unicode", method="xml")
    assert res == elem_str
    assert res == '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>x</mi></math>'


def test_mathml_result_repr_html():
    res = convert("x^2")
    html_repr = res._repr_html_()
    assert html_repr == res
    assert isinstance(html_repr, str)
    assert "<msup><mi>x</mi><mn>2</mn></msup>" in html_repr


def test_mathml_result_repr_mimebundle():
    res = convert("x^2")
    bundle = res._repr_mimebundle_()
    assert isinstance(bundle, dict)
    assert "text/html" in bundle
    assert "text/plain" in bundle
    assert bundle["text/html"] == res
    assert bundle["text/plain"] == str(res)
    bundle_filtered = res._repr_mimebundle_(include={"text/html"}, exclude={})
    assert bundle_filtered["text/html"] == res
    assert bundle_filtered["text/plain"] == str(res)


def test_convert_block_returns_mathml_result():
    res = convert("x", display="block")
    assert isinstance(res, MathMLResult)
    assert isinstance(res, str)
    assert '<mstyle displaystyle="true">' in res
    assert res._repr_html_() == res
    assert res._repr_mimebundle_()["text/html"] == res


def test_mathml_result_direct_instantiation():
    raw_xml = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>z</mi></math>'
    result = MathMLResult(raw_xml)
    assert isinstance(result, str)
    assert isinstance(result, MathMLResult)
    assert result == raw_xml
    assert result._repr_html_() == raw_xml
    assert result._repr_mimebundle_() == {"text/html": raw_xml, "text/plain": raw_xml}
