"""asciimath2mathml - Convert AsciiMath strings to MathML markup."""

from asciimath2mathml.core import (
    MathMLResult,
    clear_cache,
    configure_cache,
    convert,
    convert_to_element,
    get_cache_info,
)
from asciimath2mathml.exceptions import AsciiMathError, AsciiMathSyntaxError

__all__ = [
    "AsciiMathError",
    "AsciiMathSyntaxError",
    "MathMLResult",
    "clear_cache",
    "configure_cache",
    "convert",
    "convert_to_element",
    "get_cache_info",
]
__version__ = "0.2.0"
