"""asciimath2mathml - Convert AsciiMath strings to MathML markup."""

from asciimath2mathml.core import convert, convert_to_element
from asciimath2mathml.exceptions import AsciiMathError, AsciiMathSyntaxError

__all__ = [
    "AsciiMathError",
    "AsciiMathSyntaxError",
    "convert",
    "convert_to_element",
]
__version__ = "0.2.0"
