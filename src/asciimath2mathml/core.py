"""Core compiler execution loop and Lark interface."""

from __future__ import annotations

import re
import threading
import xml.etree.ElementTree as ET
from functools import lru_cache
from importlib.resources import files
from typing import Any, Literal, Protocol, cast

from lark import Lark, UnexpectedInput

from asciimath2mathml.exceptions import AsciiMathSyntaxError
from asciimath2mathml.transformer import MathMLTransformer

# Module-level parser instance (lazy-loaded, guarded by _PARSER_LOCK)
_parser: Lark | None = None
_PARSER_LOCK = threading.Lock()


def _get_parser() -> Lark:
    """Get or create the Lark parser instance safely across threads."""
    global _parser
    parser = _parser
    if parser is None:
        with _PARSER_LOCK:
            parser = _parser
            if parser is None:
                grammar_path = files("asciimath2mathml").joinpath("grammar.lark")
                grammar = grammar_path.read_text(encoding="utf-8")
                parser = Lark(
                    grammar,
                    parser="earley",
                    ambiguity="resolve",
                    keep_all_tokens=True,
                )
                _parser = parser
    return parser


_INVALID_XML_CHARS_RE = re.compile(r"[^\x09\x0A\x0D\x20-\uD7FF\uE000-\uFFFD\U00010000-\U0010FFFF]")


def _sanitize_xml_chars(text: str) -> str:
    """Replace characters invalid in XML 1.0 with the Unicode replacement character."""
    return _INVALID_XML_CHARS_RE.sub("\ufffd", text)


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
    asciimath_string = _sanitize_xml_chars(asciimath_string)
    is_block = display == "block"

    attrib: dict[str, str] = {"xmlns": xmlns} if xmlns else {}
    if is_block:
        attrib["display"] = "block"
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
    except UnexpectedInput as err:
        if strict:
            line: int | None = getattr(err, "line", None)
            column: int | None = getattr(err, "column", None)

            if line is None or line < 1 or column is None or column < 1:
                raw_lines = asciimath_string.split("\n") if asciimath_string else [""]
                line = max(1, len(raw_lines))
                column = max(1, len(raw_lines[-1]) + 1)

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


class MathMLResult(str):
    """A string subclass that renders as MathML in Jupyter/IPython notebooks."""

    def _repr_html_(self) -> str:
        """Return the MathML string for rich HTML rendering in Jupyter."""
        return self

    def _repr_mimebundle_(self, **kwargs: object) -> dict[str, str]:
        """Return a MIME bundle for IPython display system."""
        return {"text/html": self, "text/plain": str(self)}


def _convert_uncached(
    asciimath_string: str, display: Literal["inline", "block"] = "inline"
) -> MathMLResult:
    elem = convert_to_element(asciimath_string, display=display)
    return MathMLResult(ET.tostring(elem, encoding="unicode", method="xml"))


_cached_convert = lru_cache(maxsize=512)(_convert_uncached)


class CacheInfo(Protocol):
    """Public protocol matching functools._CacheInfo."""

    @property
    def hits(self) -> int: ...

    @property
    def misses(self) -> int: ...

    @property
    def maxsize(self) -> int | None: ...

    @property
    def currsize(self) -> int: ...


def clear_cache() -> None:
    """Clear the convert() LRU cache."""
    _cached_convert.cache_clear()


def get_cache_info() -> CacheInfo:
    """Return cache statistics (hits, misses, maxsize, currsize) for convert()."""
    return _cached_convert.cache_info()


def configure_cache(maxsize: int | None = 512) -> None:
    """Reconfigure the conversion LRU cache capacity.

    :param maxsize: Maximum cache size. Pass None for unlimited, or 0 to disable caching.
    """
    global _cached_convert
    if maxsize is not None and maxsize < 0:
        maxsize = 0
    _cached_convert = lru_cache(maxsize=maxsize)(_convert_uncached)


class ConvertCallable(Protocol):
    """Protocol for convert() callable with cache management methods."""

    def __call__(
        self, asciimath_string: str, display: Literal["inline", "block"] = "inline"
    ) -> MathMLResult: ...

    def cache_clear(self) -> None: ...

    def cache_info(self) -> CacheInfo: ...

    @property
    def __wrapped__(self) -> Any: ...


def _convert(asciimath_string: str, display: Literal["inline", "block"] = "inline") -> MathMLResult:
    """Compiles an AsciiMath string into valid presentational MathML markup.

    Results are memoized via an LRU cache (capacity: 512 unique
    ``(asciimath_string, display)`` pairs by default). Cache hits return in
    sub-microsecond time. Call ``convert.cache_clear()`` or ``clear_cache()``
    to flush the cache if needed, or ``configure_cache()`` to adjust cache capacity.

    :param asciimath_string: Raw text formula notation input string.
    :param display: Display mode, "inline" (default) or "block". If "block",
        enables paragraph block centering via ``<mstyle displaystyle="true">``.
    :return: Validated XML/XHTML string (as MathMLResult) with proper MathML namespace declarations.
    """
    return _cached_convert(asciimath_string, display)


_convert.cache_clear = clear_cache  # type: ignore[attr-defined]
_convert.cache_info = get_cache_info  # type: ignore[attr-defined]
_convert.__wrapped__ = _convert_uncached  # type: ignore[attr-defined]

_convert.__name__ = "convert"
convert: ConvertCallable = cast(ConvertCallable, _convert)
