"""Core compiler execution loop and Lark interface."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from functools import lru_cache
from importlib.resources import files
from typing import Literal

from lark import Lark, ParseError

from asciimath2mathml.exceptions import AsciiMathSyntaxError
from asciimath2mathml.transformer import MathMLTransformer

# Module-level parser instance (lazy-loaded)
_parser: Lark | None = None


def _get_parser() -> Lark:
    """Get or create the Lark parser instance."""
    global _parser
    if _parser is None:
        grammar_path = files("asciimath2mathml").joinpath("grammar.lark")
        grammar = grammar_path.read_text(encoding="utf-8")
        _parser = Lark(grammar, parser="earley", ambiguity="resolve", keep_all_tokens=True)
    return _parser


def convert_to_element(
    asciimath_string: str,
    *,
    display: Literal["inline", "block"] = "inline",
    parent: ET.Element | None = None,
    strict: bool = False,
    indent: int | None = None,
    xmlns: str | None = "http://www.w3.org/1998/Math/MathML",
) -> ET.Element:
    """Compile an AsciiMath string into an XML ElementTree Element.

    :param asciimath_string: Raw text formula notation input string.
    :param display: Display mode, "inline" (default) or "block".
    :param parent: Optional parent element to which the <math> element is appended.
    :param strict: If True, raise AsciiMathSyntaxError when input cannot be parsed.
    :param indent: Optional indentation level in spaces for pretty-printing.
    :param xmlns: XML namespace for the <math> element, or None/"" to omit.
    :return: The root <math> ET.Element.
    """
    is_block = display == "block"
    attrib: dict[str, str] = {"xmlns": xmlns} if xmlns else {}
    try:
        parser = _get_parser()
        tree = parser.parse(asciimath_string)
        transformer = MathMLTransformer()
        result = transformer.transform(tree)

        math = ET.Element("math", attrib=attrib)
        if is_block:
            style = ET.SubElement(math, "mstyle", displaystyle="true")
            style.append(result)
        else:
            math.append(result)
    except (ParseError, Exception) as err:
        if strict:
            line: int | None = getattr(err, "line", None)
            column: int | None = getattr(err, "column", None)

            if isinstance(err, ParseError) and (
                line is None or line < 1 or column is None or column < 1
            ):
                raw_lines = asciimath_string.split("\n") if asciimath_string else [""]
                line = max(1, len(raw_lines))
                column = max(1, len(raw_lines[-1]) + 1)
            elif line is not None and line < 1:
                line = None
                column = None

            token_str: str | None = None
            raw_token = getattr(err, "token", None)
            if raw_token is not None:
                token_val = getattr(raw_token, "value", None)
                if token_val:
                    token_str = str(token_val)
                elif getattr(raw_token, "type", None):
                    token_str = str(raw_token.type)
                else:
                    token_str = str(raw_token) if str(raw_token) else None
            elif (char := getattr(err, "char", None)) is not None:
                token_str = str(char)

            details: str | None = None
            err_str = str(err).strip()
            if err_str:
                details = err_str.splitlines()[0].strip()

            if line is not None and column is not None:
                msg = f"Invalid AsciiMath syntax at line {line}, col {column}: {asciimath_string!r}"
            else:
                msg = f"Invalid AsciiMath syntax: {asciimath_string!r}"

            raise AsciiMathSyntaxError(
                msg,
                line=line,
                column=column,
                details=details,
                token=token_str,
            ) from err
        math = ET.Element("math", attrib=attrib)
        mtext = ET.SubElement(math, "mtext")
        mtext.text = asciimath_string

    if indent is not None:
        ET.indent(math, space=" " * indent)

    if parent is not None:
        parent.append(math)

    return math


@lru_cache(maxsize=512)
def convert(asciimath_string: str, display: Literal["inline", "block"] = "inline") -> str:
    """Compiles an AsciiMath string into valid presentational MathML markup.

    Results are memoized via an LRU cache (capacity: 512 unique
    ``(asciimath_string, display)`` pairs).  Cache hits return in
    sub-microsecond time.  Call ``convert.cache_clear()`` to flush the cache
    if needed (e.g., in long-running processes with highly varied input).

    :param asciimath_string: Raw text formula notation input string.
    :param display: Display mode, "inline" (default) or "block". If "block",
        enables paragraph block centering via ``<mstyle displaystyle="true">``.
    :return: Validated XML/XHTML string with proper MathML namespace declarations.
    """
    elem = convert_to_element(asciimath_string, display=display)
    return ET.tostring(elem, encoding="unicode", method="xml")
