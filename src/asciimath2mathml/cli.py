"""Command-line interface for asciimath2mathml."""

from __future__ import annotations

import argparse
import io
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Literal

from asciimath2mathml import __version__, convert_to_element
from asciimath2mathml.exceptions import AsciiMathSyntaxError


def main(args: list[str] | None = None) -> int:
    """Entrypoint for the asciimath2mathml command-line tool.

    :param args: Command line arguments (uses sys.argv[1:] if None).
    :return: Exit code (0 on success, non-zero on error).
    """
    parser = argparse.ArgumentParser(
        prog="asciimath2mathml",
        description="Convert AsciiMath strings to MathML markup.",
    )
    parser.add_argument(
        "formula",
        nargs="?",
        default=None,
        help="AsciiMath formula to convert.",
    )
    parser.add_argument(
        "-f",
        "--file",
        type=Path,
        default=None,
        help="Path to input file containing AsciiMath formula(s).",
    )
    parser.add_argument(
        "-b",
        "--block",
        action="store_true",
        help='Set display="block" (displaystyle="true").',
    )
    parser.add_argument(
        "-p",
        "--pretty",
        action="store_true",
        help="Pretty-print output XML with indentation.",
    )
    parser.add_argument(
        "-s",
        "--strict",
        action="store_true",
        help="Enable strict mode (fails on syntax errors).",
    )
    parser.add_argument(
        "--no-xmlns",
        action="store_true",
        help="Omit xmlns attribute from output <math> element.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Optional output file destination (writes to stdout if omitted).",
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    parsed = parser.parse_args(args)

    # Input handling priority:
    # 1. Positional formula if provided.
    # 2. --file if provided.
    # 3. Piped stdin / redirected input if stdin is not a tty or stdin text is available.
    raw_input: str | None = None

    if parsed.formula is not None:
        raw_input = parsed.formula
    elif parsed.file is not None:
        try:
            raw_input = parsed.file.read_text(encoding="utf-8")
        except OSError as err:
            sys.stderr.write(f"Error reading input file: {err}\n")
            if args is None:
                sys.exit(1)
            return 1
    else:
        if sys.stdin is not None:
            try:
                is_tty = sys.stdin.isatty()
            except (AttributeError, io.UnsupportedOperation):
                is_tty = True
        else:
            is_tty = True

        if not is_tty:
            content = sys.stdin.read()
            if content.strip():
                raw_input = content.strip()

    if raw_input is None:
        parser.print_help(sys.stderr)
        if args is None:
            sys.exit(1)
        return 1

    # Convert AsciiMath to MathML Element
    indent = 2 if parsed.pretty else None
    display: Literal["inline", "block"] = "block" if parsed.block else "inline"

    try:
        element = convert_to_element(
            raw_input.strip(),
            display=display,
            strict=parsed.strict,
            indent=indent,
        )
    except AsciiMathSyntaxError as err:
        sys.stderr.write(f"Error: {err}\n")
        if args is None:
            sys.exit(1)
        return 1

    if parsed.no_xmlns:
        element.attrib.pop("xmlns", None)

    output_str = ET.tostring(element, encoding="unicode", method="xml")

    if parsed.output is not None:
        try:
            parsed.output.write_text(output_str + "\n", encoding="utf-8")
        except OSError as err:
            sys.stderr.write(f"Error writing output file: {err}\n")
            if args is None:
                sys.exit(1)
            return 1
    else:
        sys.stdout.write(output_str + "\n")

    return 0
