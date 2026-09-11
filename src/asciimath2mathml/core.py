"""Core compiler execution loop and Lark interface."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from functools import lru_cache
from importlib.resources import files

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


@lru_cache(maxsize=512)
def convert(asciimath_string: str, display_block: bool = False) -> str:
    """Compiles an AsciiMath string into valid presentational MathML markup.

    Results are memoized via an LRU cache (capacity: 512 unique
    ``(asciimath_string, display_block)`` pairs).  Cache hits return in
    sub-microsecond time.  Call ``convert.cache_clear()`` to flush the cache
    if needed (e.g., in long-running processes with highly varied input).

    :param asciimath_string: Raw text formula notation input string.
    :param display_block: True enables paragraph block centering via
        ``<mstyle displaystyle="true">``.
    :return: Validated XML/XHTML string with proper MathML namespace declarations.
    """
    try:
        parser = _get_parser()
        tree = parser.parse(asciimath_string)
        transformer = MathMLTransformer()
        result = transformer.transform(tree)

        # Build the output MathML structure
        math = ET.Element("math", xmlns="http://www.w3.org/1998/Math/MathML")

        if display_block:
            style = ET.SubElement(math, "mstyle", displaystyle="true")
            style.append(result)
        else:
            math.append(result)

        return ET.tostring(math, encoding="unicode", method="xml")

    except (ParseError, Exception):
        # Defensive fallback - wrap escaped raw input in mtext
        math = ET.Element("math", xmlns="http://www.w3.org/1998/Math/MathML")
        mtext = ET.SubElement(math, "mtext")
        mtext.text = asciimath_string
        return ET.tostring(math, encoding="unicode", method="xml")


def convert_to_element(
    asciimath_string: str,
    *,
    display: str = "inline",
    display_block: bool = False,
    parent: ET.Element | None = None,
    strict: bool = False,
    indent: int | None = None,
) -> ET.Element:
    """Compile an AsciiMath string into an XML ElementTree Element.

    :param asciimath_string: Raw text formula notation input string.
    :param display: Display mode, "inline" (default) or "block".
    :param display_block: Backward-compatible alias for display="block".
    :param parent: Optional parent element to which the <math> element is appended.
    :param strict: If True, raise AsciiMathSyntaxError when input cannot be parsed.
    :param indent: Optional indentation level in spaces for pretty-printing.
    :return: The root <math> ET.Element.
    """
    is_block = (display == "block") or display_block
    try:
        parser = _get_parser()
        tree = parser.parse(asciimath_string)
        transformer = MathMLTransformer()
        result = transformer.transform(tree)

        math = ET.Element("math", xmlns="http://www.w3.org/1998/Math/MathML")
        if is_block:
            style = ET.SubElement(math, "mstyle", displaystyle="true")
            style.append(result)
        else:
            math.append(result)
    except (ParseError, Exception) as err:
        if strict:
            raise AsciiMathSyntaxError(asciimath_string) from err
        math = ET.Element("math", xmlns="http://www.w3.org/1998/Math/MathML")
        mtext = ET.SubElement(math, "mtext")
        mtext.text = asciimath_string

    if indent is not None:
        ET.indent(math, space=" " * indent)

    if parent is not None:
        parent.append(math)

    return math
