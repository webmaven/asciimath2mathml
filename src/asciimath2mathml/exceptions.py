"""Exceptions for asciimath2mathml."""

from __future__ import annotations

__all__ = ["AsciiMathError", "AsciiMathSyntaxError"]


class AsciiMathError(Exception):
    """Base exception for asciimath2mathml."""


class AsciiMathSyntaxError(AsciiMathError):
    """Raised when strict=True and input cannot be parsed."""

    def __init__(
        self,
        message: str,
        *,
        line: int | None = None,
        column: int | None = None,
        details: str | None = None,
        token: str | None = None,
    ) -> None:
        super().__init__(message)
        self.line = line
        self.column = column
        self.details = details
        self.token = token
