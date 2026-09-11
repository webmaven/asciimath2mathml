"""Tests for Core API & DX enhancements."""

import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

import asciimath2mathml
from asciimath2mathml import (
    AsciiMathError,
    AsciiMathSyntaxError,
    convert,
    convert_to_element,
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
    assert hasattr(asciimath2mathml, "__all__")
    assert "convert_to_element" in asciimath2mathml.__all__
    assert "AsciiMathError" in asciimath2mathml.__all__
    assert "AsciiMathSyntaxError" in asciimath2mathml.__all__


def test_top_level_imports():
    assert callable(convert_to_element)
    assert issubclass(AsciiMathSyntaxError, Exception)
    assert issubclass(AsciiMathError, Exception)
