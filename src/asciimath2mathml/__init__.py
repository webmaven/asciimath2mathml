"""asciimath2mathml - Convert AsciiMath strings to MathML markup."""

from asciimath2mathml.core import (
    MATHML_NS,
    CacheInfo,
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
    __version__ = "0.3.0b2.dev0"

__all__ = [
    "MATHML_NS",
    "AsciiMathError",
    "AsciiMathSyntaxError",
    "CacheInfo",
    "MathMLResult",
    "__version__",
    "clear_cache",
    "configure_cache",
    "convert",
    "convert_to_element",
    "get_cache_info",
]
