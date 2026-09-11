"""Exceptions for asciimath2mathml."""


class AsciiMathError(Exception):
    """Base exception for asciimath2mathml."""


class AsciiMathSyntaxError(AsciiMathError):
    """Raised when strict=True and input cannot be parsed."""
