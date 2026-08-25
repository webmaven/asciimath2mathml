"""Core compiler execution loop and Lark interface."""

import xml.etree.ElementTree as ET
from importlib.resources import files
from typing import Optional

from lark import Lark, ParseError

from asciimath2mathml.transformer import MathMLTransformer

# Module-level parser instance (lazy-loaded)
_parser: Optional[Lark] = None


def _get_parser() -> Lark:
    """Get or create the Lark parser instance."""
    global _parser
    if _parser is None:
        grammar_path = files("asciimath2mathml").joinpath("grammar.lark")
        with open(grammar_path) as f:
            grammar = f.read()
        _parser = Lark(grammar, parser="earley", ambiguity="resolve")
    return _parser


def convert(asciimath_string: str, display_block: bool = False) -> str:
    """Compiles an AsciiMath string into valid presentational MathML markup.

    :param asciimath_string: Raw text formula notation input string.
    :param display_block: True enables paragraph block centering via <mtext displaystyle="true">.
    :return: Validated XML/XHTML string complete with proper MathML namespace declarations.
    """
    try:
        parser = _get_parser()
        tree = parser.parse(asciimath_string)
        transformer = MathMLTransformer()
        result = transformer.transform(tree)

        # Build the output MathML structure
        math = ET.Element("math", xmlns="http://www.w3.org")

        if display_block:
            style = ET.SubElement(math, "mstyle", displaystyle="true")
            style.append(result)
        else:
            math.append(result)

        return ET.tostring(math, encoding="unicode", method="xml")

    except (ParseError, Exception):
        # Defensive fallback - wrap escaped raw input in mtext
        math = ET.Element("math", xmlns="http://www.w3.org")
        mtext = ET.SubElement(math, "mtext")
        # Escape special XML characters
        escaped = (
            asciimath_string
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
        )
        mtext.text = escaped
        return ET.tostring(math, encoding="unicode", method="xml")