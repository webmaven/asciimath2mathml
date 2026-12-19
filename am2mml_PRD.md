## Product Requirement Document (PRD): asciimath2mathml## 1. Executive Summary
asciimath2mathml is an independent, single-purpose, zero-dependency Python utility designed to compile AsciiMath strings into highly structured, semantically accurate XHTML MathML strings.
Optimized explicitly for fast, stateless, in-memory execution, it functions as the direct functional peer to the latex2mathml library. It guarantees native runtime support in standard Python environments and browser-based WebAssembly contexts via Pyodide.
## 2. Product Objectives & Principles

* Generativity: Deliver a decoupled, modular utility that effortlessly drops into static site generators (SSGs), browser editors, or e-book compilation layers without forcing architectural constraints onto the parent application.
* Minimalistic Scope: Do not provide formatting layouts, paragraph creation, multi-file reading loops, or multi-directional syntax translations (e.g., LaTeX output).
* Zero Runtime Dependencies: The package must restrict its external footprints exclusively to Python's built-in standard library or common foundational engines (e.g., Lark) that are safely presumed to already exist within the parent application space.

------------------------------
## 3. Scope & Target Environment## Supported Runtime Targets

* Standard Python: Compliance across Python versions $\ge$ 3.11.
* WebAssembly (Pyodide): 100% verification across micropip installations, executing purely in-browser without calling compiled C/Rust extensions.

## Compliance Profiles

* MathML Specs: Target Output compatibility with MathML Core and presentational MathML 3.0.
* Input Specs: Complete token, syntax, and operator map parsing aligned with the official AsciiMath Specification (asciimath.org).

------------------------------
## 4. Technical Architecture Requirements## 4.1 Parser Strategy
The parser shall process math code via a formal parsing engine (e.g., an EBNF grammar utilizing a Lark-based pipeline configured for Earley execution), ensuring predictable handling of structural ambiguity.
## 4.2 Data Transform Matrix
The compiler must parse raw token payloads directly into xml.etree.ElementTree.Element factories, applying correct tag maps:

| Token Variant | Target MathML Element | Contextual Rules |
|---|---|---|
| Numbers | <mn> | Handles integer boundaries, decimal floating values. |
| Identifiers | <mi> | Isolates mathematical variables, function names, greek characters. |
| Operators | <mo> | Wraps brackets, relation operators, operational symbols, structural spacing modifiers. |
| Group Blocks | <mrow> | Groups complex child sub-expressions horizontally. |
| Text Fragments | <mtext> | Handles string blocks embedded directly via matching double-quotes ("text"). |

------------------------------
## 5. Explicit API Requirements (Functional Contract)
The library public interface exposes stateless functional entrypoints:

def convert(asciimath_string: str, display: Literal["inline", "block"] = "inline") -> MathMLResult:
    """Compiles an AsciiMath string into valid presentational MathML markup.

    :param asciimath_string: Raw text formula notation input string.
    :param display: Display mode, "inline" (default) or "block" (<mstyle displaystyle="true">).
    :return: MathMLResult (str subclass) with MathML namespace and Jupyter rich-display hooks.
    """

def convert_to_element(
    asciimath_string: str,
    *,
    display: Literal["inline", "block"] = "inline",
    parent: ET.Element | None = None,
    strict: bool = False,
    indent: int | None = None,
    xmlns: str | None = "http://www.w3.org/1998/Math/MathML",
) -> ET.Element:
    """Compiles an AsciiMath string into an xml.etree.ElementTree.Element.

    When strict=True, raises AsciiMathSyntaxError on unparseable input.
    """

## Expected Architectural Behavior Specifications## Standard Inline Evaluation

convert("x^2")

Output Standard (XHTML compliant string):

<math xmlns="http://www.w3.org/1998/Math/MathML"><msup><mi>x</mi><mn>2</mn></msup></math>

## Block-Level Evaluation

convert("x^2", display="block")

Output Standard:

<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle displaystyle="true"><msup><mi>x</mi><mn>2</mn></msup></mstyle></math>

------------------------------
## 6. Functional & Structural Edge Cases
The implementation matrix must accurately capture and resolve three historically fragile AsciiMath parsing scenarios:
## 1. Matrix Structural Transformations
Multi-nested arrays wrapped via standard grouping syntax blocks must output nested row groups leveraging correct row/column layouts (<mtable>, <mtr>, <mtd>).

* Input Example: [[a, b], [c, d]]

## 2. Radical Roots and Operator Fractions
The forward slash operator / must strictly map to binary layout wrappers (<mfrac>), evaluating preceding and trailing elements into explicit numerator and denominator scopes without leaking boundary boundaries.

* Input Example: (a + b) / (c - d)

## 3. Binding Ambiguity in Superscripts and Subscripts
The engine must safely parse mixed sequences containing both subscripts (_) and superscripts (^) bound against individual identifiers, organizing parent wrappers into correct dual-script hierarchies (<msubsup>).

* Input Example: x_1^2

------------------------------
## 7. Graceful Degradation Strategy (Defensive Fallback) & Strict Mode
By default (`strict=False`), if the string processor hits unexpected edge-case strings, malformed syntax tokens, or internal structural parsing faults, the compiler must never crash hard or raise fatal syntax faults to the calling application layers.
Instead, it falls back cleanly by wrapping an escaped version of the raw mathematical content into a structural plain text token wrapper. For validation workflows, `convert_to_element(..., strict=True)` (and CLI `-s`/`--strict`) raises `AsciiMathSyntaxError` (subclass of `AsciiMathError`) with `.line`, `.column`, `.token`, and `.details`. This preserves document compilation pipelines (such as continuous static site generator loops or automated e-book bundling compilation chains):

<!-- Example fallback output for malformed equations -->
<math xmlns="http://www.w3.org/1998/Math/MathML"><mtext>x^2 + [broken syntax</mtext></math>

------------------------------
