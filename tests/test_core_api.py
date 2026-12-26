"""Tests for the public Python API, error diagnostics, thread safety, and LRU cache."""

from __future__ import annotations

import concurrent.futures
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

import pytest

import asciimath2mathml
import asciimath2mathml.core as core_mod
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
from asciimath2mathml.transformer import MathMLTransformer


def normalize_xml(xml_str: str) -> str:
    """Round-trip through ElementTree to normalize XML string comparisons."""
    root = ET.fromstring(xml_str)
    return ET.tostring(root, encoding="unicode", method="xml")


@pytest.fixture(autouse=True)
def _reset_cache():
    """Ensure every test runs with a clean default cache and restores it afterward."""
    yield
    configure_cache(512)
    clear_cache()


# ── convert() & convert_to_element() options ─────────────────────────────────


def test_convert_to_element_returns_math_element() -> None:
    elem = convert_to_element("x")
    assert isinstance(elem, ET.Element)
    assert elem.tag == "math"


def test_convert_to_element_xmlns_attribute() -> None:
    elem = convert_to_element("x")
    assert elem.attrib.get("xmlns") == "http://www.w3.org/1998/Math/MathML"


def test_convert_to_element_xmlns_none() -> None:
    elem = convert_to_element("x", xmlns=None)
    assert "xmlns" not in elem.attrib


def test_convert_to_element_xmlns_explicit_default() -> None:
    elem = convert_to_element("x", xmlns="http://www.w3.org/1998/Math/MathML")
    assert elem.attrib.get("xmlns") == "http://www.w3.org/1998/Math/MathML"


def test_convert_to_element_xmlns_empty() -> None:
    elem = convert_to_element("x", xmlns="")
    assert "xmlns" not in elem.attrib


def test_convert_to_element_xmlns_fallback() -> None:
    elem = convert_to_element("(", strict=False, xmlns=None)
    assert "xmlns" not in elem.attrib


def test_convert_to_element_display_block() -> None:
    elem = convert_to_element("x", display="block")
    mstyle = elem.find("mstyle")
    assert mstyle is not None
    assert mstyle.attrib.get("displaystyle") == "true"


def test_convert_to_element_display_inline() -> None:
    elem = convert_to_element("x", display="inline")
    assert elem.find("mstyle") is None


def test_convert_to_element_display_block_rejected() -> None:
    with pytest.raises(TypeError):
        convert_to_element("x", display_block=True)  # type: ignore[call-arg]


def test_convert_display_block() -> None:
    res_block = convert("x", display="block")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML" display="block">'
        '<mstyle displaystyle="true"><mi>x</mi></mstyle></math>'
    )
    assert normalize_xml(res_block) == normalize_xml(expected)
    assert res_block.startswith('<math xmlns="http://www.w3.org/1998/Math/MathML" display="block">')

    res_inline = convert("x", display="inline")
    assert '<mstyle displaystyle="true">' not in res_inline

    fallback = convert("x + [broken syntax", display="block")
    expected_fallback = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML" display="block">'
        "<mtext>x + [broken syntax</mtext></math>"
    )
    assert normalize_xml(fallback) == normalize_xml(expected_fallback)


def test_convert_display_block_rejected() -> None:
    with pytest.raises(TypeError):
        convert("x", display_block=True)  # type: ignore[call-arg]


def test_convert_display_is_keyword_only() -> None:
    with pytest.raises(TypeError):
        convert("x", "block")  # type: ignore[misc]


def test_convert_unified_options_strict_indent_xmlns() -> None:
    # strict=True raises AsciiMathSyntaxError directly from convert()
    with pytest.raises(AsciiMathSyntaxError) as excinfo:
        convert("(", strict=True)
    assert excinfo.value.line == 1
    assert excinfo.value.column == 2

    # strict=True syntax errors are not cached
    clear_cache()
    with pytest.raises(AsciiMathSyntaxError):
        convert("(", strict=True)
    assert get_cache_info().currsize == 0

    # indent pretty-prints XML string
    pretty = convert("x^2", indent=2)
    assert isinstance(pretty, MathMLResult)
    assert "\n  <msup>" in pretty

    # xmlns=None and xmlns="" omit xmlns and share a cache slot
    clear_cache()
    no_ns_none = convert("x^2", xmlns=None)
    no_ns_empty = convert("x^2", xmlns="")
    assert no_ns_none == no_ns_empty == "<math><msup><mi>x</mi><mn>2</mn></msup></math>"
    info = get_cache_info()
    assert info.currsize == 1
    assert info.hits == 1
    assert info.misses == 1


@pytest.mark.parametrize("bad_display", ["", "INLINE", "center", "none"])
def test_invalid_display_raises_value_error(bad_display: str) -> None:
    with pytest.raises(ValueError, match="Invalid display mode"):
        convert("x", display=bad_display)  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="Invalid display mode"):
        convert_to_element("x", display=bad_display)  # type: ignore[arg-type]


@pytest.mark.parametrize("bad_indent", [-1, -4, True, False])
def test_invalid_indent_raises_value_error(bad_indent: int) -> None:
    with pytest.raises(ValueError, match="indent"):
        convert("x", indent=bad_indent)
    with pytest.raises(ValueError, match="indent"):
        convert_to_element("x", indent=bad_indent)


@pytest.mark.parametrize("bad_maxsize", [-1, -100, True, False])
def test_configure_cache_invalid_maxsize_raises_value_error(bad_maxsize: int) -> None:
    with pytest.raises(ValueError, match="maxsize"):
        configure_cache(bad_maxsize)


def test_convert_to_element_parent_attachment() -> None:
    parent = ET.Element("div")
    elem = convert_to_element("x", parent=parent)
    assert elem.tag == "math"
    assert list(parent) == [elem]
    assert parent[0] is elem


def test_convert_to_element_indent() -> None:
    elem = convert_to_element("x", indent=2)
    xml_str = ET.tostring(elem, encoding="unicode")
    assert "\n" in xml_str
    assert "  <mi>x</mi>" in xml_str


# ── Error diagnostics, fallback & internal exception propagation ─────────────


def test_convert_to_element_strict_valid() -> None:
    elem = convert_to_element("x + y", strict=True)
    assert isinstance(elem, ET.Element)
    assert elem.tag == "math"


def test_convert_to_element_strict_invalid_raises() -> None:
    with pytest.raises(AsciiMathSyntaxError) as excinfo:
        convert_to_element("(", strict=True)
    assert "Invalid AsciiMath syntax" in str(excinfo.value)
    assert "'('" in str(excinfo.value)


def test_asciimath_syntax_error_attributes() -> None:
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


def test_convert_to_element_strict_invalid_rich_diagnostics() -> None:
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


def test_convert_to_element_strict_unexpected_character_diagnostics() -> None:
    with pytest.raises(AsciiMathSyntaxError) as excinfo:
        convert_to_element(")", strict=True)
    err = excinfo.value
    assert err.line == 1
    assert err.column == 1
    assert err.token == ")"
    assert "line 1, col 1" in str(err)
    assert "')'" in str(err)


def test_convert_to_element_strict_multiline_diagnostics() -> None:
    with pytest.raises(AsciiMathSyntaxError) as excinfo:
        convert_to_element("x +\n)", strict=True)
    err = excinfo.value
    assert err.line == 2
    assert err.column == 1
    assert "line 2, col 1" in str(err)


def test_convert_to_element_strict_generic_exception_propagates(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def mock_parse(self: object, text: str) -> object:
        raise RuntimeError("generic parser failure")

    monkeypatch.setattr("lark.Lark.parse", mock_parse)
    with pytest.raises(RuntimeError, match="generic parser failure"):
        convert_to_element("x", strict=True)


def test_internal_transformer_error_propagates_when_strict_false() -> None:
    with (
        patch.object(MathMLTransformer, "transform", side_effect=RuntimeError("boom")),
        pytest.raises(RuntimeError, match="boom"),
    ):
        convert_to_element("a + b", strict=False)


def test_internal_transformer_error_propagates_when_strict_true() -> None:
    with (
        patch.object(MathMLTransformer, "transform", side_effect=ValueError("internal")),
        pytest.raises(ValueError, match="internal"),
    ):
        convert_to_element("a + b", strict=True)


def test_convert_to_element_non_strict_invalid_fallback() -> None:
    elem = convert_to_element("(", strict=False)
    assert isinstance(elem, ET.Element)
    assert elem.tag == "math"
    mtext = elem.find("mtext")
    assert mtext is not None
    assert mtext.text == "("

    res_special = convert("x & < > [broken syntax")
    expected_special = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        "<mtext>x &amp; &lt; &gt; [broken syntax</mtext>"
        "</math>"
    )
    assert normalize_xml(res_special) == normalize_xml(expected_special)


def test_asciimath_syntax_error_subclass_of_asciimath_error() -> None:
    assert issubclass(AsciiMathSyntaxError, AsciiMathError)


def test_asciimath_error_subclass_of_exception() -> None:
    assert issubclass(AsciiMathError, Exception)


# ── Package exports & thread-safe parser initialization ──────────────────────


def test_py_typed_file_exists() -> None:
    pkg_dir = Path(asciimath2mathml.__file__).parent
    py_typed = pkg_dir / "py.typed"
    assert py_typed.exists()
    assert py_typed.is_file()


def test_top_level_exports() -> None:
    for symbol in (
        "MATHML_NS",
        "CacheInfo",
        "convert",
        "convert_to_element",
        "AsciiMathError",
        "AsciiMathSyntaxError",
        "MathMLResult",
        "clear_cache",
        "configure_cache",
        "get_cache_info",
    ):
        assert hasattr(asciimath2mathml, symbol)
        assert symbol in asciimath2mathml.__all__
    assert not hasattr(asciimath2mathml, "ConvertCallable")
    assert "ConvertCallable" not in asciimath2mathml.__all__


def test_top_level_imports() -> None:
    assert callable(convert_to_element)
    assert callable(clear_cache)
    assert callable(configure_cache)
    assert callable(get_cache_info)
    assert issubclass(AsciiMathSyntaxError, Exception)
    assert issubclass(AsciiMathError, Exception)
    assert issubclass(MathMLResult, str)


def test_concurrent_cold_get_parser_single_instance(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(core_mod, "_parser", None)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        parsers = list(pool.map(lambda _: core_mod._get_parser(), range(16)))
    first = parsers[0]
    assert all(p is first for p in parsers)


# ── LRU cache & MathMLResult contracts ───────────────────────────────────────


def test_get_cache_info_initial_state() -> None:
    clear_cache()
    info = get_cache_info()
    assert info.hits == 0
    assert info.misses == 0
    assert info.maxsize == 512
    assert info.currsize == 0


def test_cache_hits_and_misses() -> None:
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


def test_clear_cache() -> None:
    convert("a + b")
    assert get_cache_info().currsize > 0
    clear_cache()
    info = get_cache_info()
    assert info.currsize == 0
    assert info.hits == 0
    assert info.misses == 0


def test_configure_cache_maxsize() -> None:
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


def test_configure_cache_zero_disables_caching() -> None:
    configure_cache(maxsize=0)
    assert get_cache_info().maxsize == 0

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


def test_configure_cache_unlimited() -> None:
    configure_cache(maxsize=None)
    assert get_cache_info().maxsize is None
    convert("beta")
    assert get_cache_info().currsize == 1


def test_configure_cache_default_reset() -> None:
    configure_cache(maxsize=20)
    assert get_cache_info().maxsize == 20
    configure_cache()
    assert get_cache_info().maxsize == 512


def test_convert_has_no_monkey_patched_cache_attributes() -> None:
    assert not hasattr(convert, "cache_clear")
    assert not hasattr(convert, "cache_info")
    assert not hasattr(convert, "__wrapped__")


def test_convert_lru_eviction_and_concurrent_access() -> None:
    configure_cache(maxsize=3)
    convert("a")
    convert("b")
    convert("c")
    # Touch "a" so "b" becomes least recently used
    convert("a")
    convert("d")
    info = get_cache_info()
    assert info.currsize == 3
    assert info.hits == 1
    assert info.misses == 4
    # "a" should still hit, "b" should have been evicted
    convert("a")
    assert get_cache_info().hits == 2
    convert("b")
    assert get_cache_info().misses == 5

    # Concurrent multi-threaded convert + clear/configure must remain consistent
    configure_cache(maxsize=16)

    def worker(idx: int) -> str:
        return convert(f"x_{idx % 8}^2", display="block" if idx % 2 else "inline")

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(worker, range(64)))
    assert len(results) == 64
    assert all(isinstance(r, MathMLResult) for r in results)
    assert get_cache_info().currsize <= 16


def test_options_keyed_separately_in_cache() -> None:
    clear_cache()
    r_inline = convert("x", display="inline")
    r_block = convert("x", display="block")
    r_pretty = convert("x", indent=2)
    r_no_ns = convert("x", xmlns=None)
    assert len({r_inline, r_block, r_pretty, r_no_ns}) == 4
    assert get_cache_info().currsize == 4


def test_convert_returns_mathml_result() -> None:
    res = convert("x")
    assert isinstance(res, str)
    assert isinstance(res, MathMLResult)


def test_mathml_result_equality_with_element_tostring() -> None:
    res = convert("x")
    elem = convert_to_element("x")
    elem_str = ET.tostring(elem, encoding="unicode", method="xml")
    assert res == elem_str
    assert res == '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>x</mi></math>'


def test_mathml_result_repr_html() -> None:
    res = convert("x^2")
    html_repr = res._repr_html_()
    assert html_repr == res
    assert isinstance(html_repr, str)
    assert "<msup><mi>x</mi><mn>2</mn></msup>" in html_repr


def test_mathml_result_repr_mimebundle() -> None:
    res = convert("x^2")
    bundle = res._repr_mimebundle_()
    assert bundle == {"text/html": res, "text/plain": str(res)}
    bundle_filtered = res._repr_mimebundle_(include={"text/html"}, exclude={})
    assert bundle_filtered == {"text/html": res, "text/plain": str(res)}


def test_convert_block_returns_mathml_result() -> None:
    res = convert("x", display="block")
    assert isinstance(res, MathMLResult)
    assert '<mstyle displaystyle="true">' in res
    assert res._repr_html_() == res
    assert res._repr_mimebundle_()["text/html"] == res


def test_mathml_result_direct_instantiation() -> None:
    raw_xml = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mi>z</mi></math>'
    result = MathMLResult(raw_xml)
    assert isinstance(result, MathMLResult)
    assert result == raw_xml
    assert result._repr_html_() == raw_xml
    assert result._repr_mimebundle_() == {"text/html": raw_xml, "text/plain": raw_xml}
