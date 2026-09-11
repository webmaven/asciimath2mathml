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

try:
    from importlib.metadata import PackageNotFoundError, version

    __version__ = version("asciimath2mathml")
except PackageNotFoundError:
    __version__ = "0.3.0b1.dev0"

__all__ = [
    "AsciiMathError",
    "AsciiMathSyntaxError",
    "MathMLResult",
    "__version__",
    "clear_cache",
    "configure_cache",
    "convert",
    "convert_to_element",
    "get_cache_info",
]
