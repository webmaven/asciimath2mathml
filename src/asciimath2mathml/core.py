"""Core compiler execution loop and Lark interface."""

from __future__ import annotations

import re
import threading
import xml.etree.ElementTree as ET
from collections import OrderedDict
from importlib.resources import files
from typing import Literal, NamedTuple

from lark import Lark, UnexpectedInput

from asciimath2mathml.exceptions import AsciiMathSyntaxError
from asciimath2mathml.transformer import MathMLTransformer

__all__ = [
    "MATHML_NS",
    "CacheInfo",
    "MathMLResult",
    "clear_cache",
    "configure_cache",
    "convert",
    "convert_to_element",
    "get_cache_info",
]

MATHML_NS: str = "http://www.w3.org/1998/Math/MathML"
_VALID_DISPLAY_MODES: frozenset[str] = frozenset({"inline", "block"})

# Module-level parser instance (lazy-loaded, guarded by _PARSER_LOCK)
_parser: Lark | None = None
_PARSER_LOCK = threading.Lock()


def _validate_options(display: str, indent: int | None) -> None:
    """Validate `display` and `indent` options fail-fast."""
    if display not in _VALID_DISPLAY_MODES:
        raise ValueError(f"Invalid display mode {display!r}; expected 'inline' or 'block'.")
    if indent is not None and (isinstance(indent, bool) or indent < 0):
        raise ValueError(f"indent must be a non-negative integer or None, got {indent!r}.")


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
    xmlns: str | None = MATHML_NS,
) -> ET.Element:
    """Compile an AsciiMath string into an XML ElementTree Element.

    :param asciimath_string: Raw text formula notation input string.
    :param display: Display mode, "inline" (default) or "block".
    :param parent: Optional parent element to which the <math> element is appended.
    :param strict: If True, raise AsciiMathSyntaxError when input cannot be parsed.
    :param indent: Optional non-negative indentation level in spaces for pretty-printing.
    :param xmlns: XML namespace for the <math> element, or None/"" to omit.
    :raises ValueError: If ``display`` is not ``"inline"``/``"block"`` or ``indent`` is negative.
    :return: The root <math> ET.Element.
    """
    _validate_options(display=display, indent=indent)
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


class CacheInfo(NamedTuple):
    """Cache statistics for ``convert()``."""

    hits: int
    misses: int
    maxsize: int | None
    currsize: int


_CacheKey = tuple[str, Literal["inline", "block"], bool, int | None, str | None]
_CACHE_LOCK = threading.Lock()
_CACHE: OrderedDict[_CacheKey, MathMLResult] = OrderedDict()
_CACHE_MAXSIZE: int | None = 512
_CACHE_HITS = 0
_CACHE_MISSES = 0
_CACHE_GENERATION = 0


def clear_cache() -> None:
    """Clear the convert() LRU cache and reset statistics."""
    global _CACHE_HITS, _CACHE_MISSES, _CACHE_GENERATION
    with _CACHE_LOCK:
        _CACHE.clear()
        _CACHE_HITS = 0
        _CACHE_MISSES = 0
        _CACHE_GENERATION += 1


def get_cache_info() -> CacheInfo:
    """Return cache statistics (hits, misses, maxsize, currsize) for convert()."""
    with _CACHE_LOCK:
        return CacheInfo(
            hits=_CACHE_HITS,
            misses=_CACHE_MISSES,
            maxsize=_CACHE_MAXSIZE,
            currsize=len(_CACHE),
        )


def configure_cache(maxsize: int | None = 512) -> None:
    """Reconfigure the conversion LRU cache capacity.

    :param maxsize: Maximum cache size. Pass None for unlimited, or 0 to disable caching.
    :raises ValueError: If ``maxsize`` is negative or a ``bool``.
    """
    global _CACHE_MAXSIZE, _CACHE_HITS, _CACHE_MISSES, _CACHE_GENERATION
    if maxsize is not None and (isinstance(maxsize, bool) or maxsize < 0):
        raise ValueError(f"maxsize must be a non-negative integer or None, got {maxsize!r}.")
    with _CACHE_LOCK:
        _CACHE_MAXSIZE = maxsize
        _CACHE.clear()
        _CACHE_HITS = 0
        _CACHE_MISSES = 0
        _CACHE_GENERATION += 1


def convert(
    asciimath_string: str,
    *,
    display: Literal["inline", "block"] = "inline",
    strict: bool = False,
    indent: int | None = None,
    xmlns: str | None = MATHML_NS,
) -> MathMLResult:
    """Compile an AsciiMath string into valid Presentation MathML markup.

    Results are memoized via a thread-safe bounded LRU cache (capacity: 512 unique
    ``(asciimath_string, display, strict, indent, xmlns)`` combinations by default).
    Cache hits return in sub-microsecond time. Use ``clear_cache()``,
    ``get_cache_info()``, and ``configure_cache()`` to manage cache state.

    :param asciimath_string: Raw text formula notation input string.
    :param display: Display mode, "inline" (default) or "block". If "block",
        sets ``display="block"`` and wraps content in ``<mstyle displaystyle="true">``.
    :param strict: If True, raise ``AsciiMathSyntaxError`` when input cannot be parsed.
    :param indent: Optional non-negative indentation level in spaces for pretty-printing.
    :param xmlns: XML namespace for the ``<math>`` element, or ``None``/``""`` to omit.
    :raises ValueError: If ``display`` is invalid or ``indent`` is negative.
    :raises AsciiMathSyntaxError: If ``strict=True`` and input cannot be parsed.
    :return: Validated XML/XHTML string (as ``MathMLResult``).
    """
    global _CACHE_HITS, _CACHE_MISSES
    _validate_options(display=display, indent=indent)
    normalized_xmlns = xmlns if xmlns else None
    key: _CacheKey = (asciimath_string, display, strict, indent, normalized_xmlns)

    with _CACHE_LOCK:
        generation = _CACHE_GENERATION
        maxsize = _CACHE_MAXSIZE
        if maxsize != 0:
            cached = _CACHE.get(key)
            if cached is not None:
                _CACHE.move_to_end(key)
                _CACHE_HITS += 1
                return cached
        _CACHE_MISSES += 1

    elem = convert_to_element(
        asciimath_string,
        display=display,
        strict=strict,
        indent=indent,
        xmlns=normalized_xmlns,
    )
    result = MathMLResult(ET.tostring(elem, encoding="unicode", method="xml"))

    if maxsize != 0:
        with _CACHE_LOCK:
            if _CACHE_GENERATION == generation and _CACHE_MAXSIZE != 0:
                if key in _CACHE:
                    _CACHE.move_to_end(key)
                else:
                    _CACHE[key] = result
                    if _CACHE_MAXSIZE is not None:
                        while len(_CACHE) > _CACHE_MAXSIZE:
                            _CACHE.popitem(last=False)
    return result
