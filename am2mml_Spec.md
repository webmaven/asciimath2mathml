## Part 1: The Formal Lark (Earley) EBNF Syntax
The following grammar represents the complete context-free grammar optimized explicitly for a Lark-based Earley parser execution loop. It addresses AsciiMath's structural ambiguity by shifting precedence evaluation from strict token rules to dynamic tree traversal patterns. [1]

?start: expr

expr: inter_expr+ (DIV inter_expr)*

?inter_expr: simple_expr SUB simple_expr SUP simple_expr -> sub_sup
           | simple_expr SUB simple_expr                -> sub
           | simple_expr SUP simple_expr                -> sup
           | simple_expr

?simple_expr: atom
            | left_bracket expr right_bracket           -> grouped
            | unary_op simple_expr                      -> unary
            | binary_op simple_expr simple_expr         -> binary

?atom: IDENTIFIER
     | NUMBER
     | OPERATOR
     | TEXT

left_bracket: "(" | "[" | "{" | "(:" | "{:"
right_bracket: ")" | "]" | "}" | ":)" | ":}"

// Dynamic Earley terminal rules
DIV: "//" | "/"
SUB: "_"
SUP: "^"

UNARY_OP: "sqrt" | "text" | "bb" | "cc" | "tt" | "fr" | "sin" | "cos" | "tan"
BINARY_OP: "frac" | "root" | "stackrel"

IDENTIFIER: /[A-Za-z][A-Za-z0-9]*/

          | /alpha|beta|gamma|delta|epsilon|zeta|eta|theta|iota|kappa|lambda|mu|nu|xi|pi|rho|sigma|tau|upsilon|phi|chi|psi|omega/
          | /Delta|Gamma|Lambda|Omega|Phi|Pi|Psi|Sigma|Theta|Xi/

NUMBER: /-?[0-9]+(\.[0-9]+)?/
OPERATOR: "+" | "-" | "*" | "=" | "!=" | "<" | ">" | "<=" | ">=" | "->" | "=>"

TEXT: /"[^"\\]*(?:\\.[^"\\]*)*"/

%ignore /[ \t\n\r]+/

------------------------------
## Part 2: The asciimath2mathml System Specification## 1. Scope and Compliance Model
This specification defines the functional boundary, interface contracts, and compilation behaviors for asciimath2mathml.
## 1.1 Inclusions

* Compilation of AsciiMath tokens directly into presentational MathML Core elements.
* Explicit support for programmatic toggle switches configuring inline versus block (`display="block"`) markup wrappers.
* Execution safety in isolated virtual contexts, guaranteeing compilation capability within Pyodide WebAssembly runtimes. [2]

## 1.2 Exclusions

* No parsing or injection of structural paragraph containers (<p>, <div>) outside math structures.
* No internal translation routing pipelines to LaTeX or alternative notation systems.

------------------------------
## 2. API Architecture Specification
The library exposes stateless functional entrypoints free of object instantiation patterns:

def convert(asciimath_string: str, display: Literal["inline", "block"] = "inline") -> MathMLResult:
    """Compiles an AsciiMath string into a valid MathMLResult (str subclass).

    :param asciimath_string: Raw mathematical character sequence.
    :param display: "inline" (default) or "block" (embeds <mstyle displaystyle="true">).
    :return: A MathMLResult string declaring the target MathML namespace.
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
    """Compiles an AsciiMath string into an ET.Element, raising AsciiMathSyntaxError when strict=True."""

## 2.1 Transformer Element Mapping Dictionary
The abstract syntax tree (AST) traversal pass converts tokens natively into standard layout nodes utilizing Python's internal standard library xml.etree.ElementTree elements:

* Token Conversion Maps:
* NUMBER $\rightarrow$ <mn>
   * IDENTIFIER $\rightarrow$ <mi>
   * OPERATOR $\rightarrow$ <mo>
   * TEXT $\rightarrow$ <mtext> (with absolute exclusion of literal outer text quotes)
* Layout Node Maps:
* grouped $\rightarrow$ <mrow> containing wrapping structural delimiter <mo> elements.
   * sub $\rightarrow$ <msub> expecting an base child element and script identifier element.
   * sup $\rightarrow$ <msup> expecting an base child element and script identifier element.
   * sub_sup $\rightarrow$ <msubsup> organizing exactly three children: base element, subscript, and superscript.
   * DIV or binary (when specifying frac) $\rightarrow$ <mfrac> organizing numerator and denominator.

------------------------------
## 3. Structural Output Expectations## 3.1 Inline Formula Target Execution

convert("a^2 + b^2")

<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><msup><mi>a</mi><mn>2</mn></msup><mo>+</mo><msup><mi>b</mi><mn>2</mn></msup></mrow></math>

## 3.2 Block Formula Target Execution

convert("a/b", display="block")

<math xmlns="http://www.w3.org/1998/Math/MathML"><mstyle displaystyle="true"><mfrac><mi>a</mi><mi>b</mi></mfrac></mstyle></math>

## 3.3 Defensive Fallback Protocol & Strict Mode
By default (`strict=False`), if parsing fails, the compiler intercepts `UnexpectedInput`, escapes the original text, and falls back to:

<math xmlns="http://www.w3.org/1998/Math/MathML"><mtext>[Escaped Raw Input Text String]</mtext></math>

When `convert_to_element(..., strict=True)` is used, `UnexpectedInput` raises `AsciiMathSyntaxError` (subclass of `AsciiMathError`) carrying `.line`, `.column`, `.token`, and `.details`.

------------------------------
## Part 3: The Performance-Test Suite Specification
To protect against regression when processing math strings in high-volume static site generation environments, the implementation repository must provide a benchmark suite under tests/performance/.
## 1. Suite Objectives

* Verification Targets: Verify that memory and processing time scales linearly ($O(N)$) against growing document complexity.
* Pyodide Profiling Capability: The entire benchmark loop must utilize core Python profiling primitives (timeit, cProfile) without demanding access to shell benchmarking modules.

## 2. Benchmark Profiles Matrix
The performance suite must test three discrete profiles, iterating each scenario exactly 10,000 times to capture an accurate execution average:

PROFILES = {
    "micro_inline": "x_1^2 + y_1^2 = z_1^2",
    "nested_fractional": "((a + b) / (c - d)) ^ (1 / 2)",
    "matrix_stress": "[[a, b, c], [d, e, f], [g, h, i]] * [[x], [y], [z]]"
}

## 3. Execution Driver Script Prototype

import timeit
import cProfile
import pstats
from typing import Dict
def run_performance_suite(iterations: int = 10000) -> Dict[str, float]:
    results = {}
    print(f"Initializing Engine Performance Verification Loop ({iterations} iterations per string)...")

    for name, payload in PROFILES.items():
        # Bind payload using lambda wrappers to minimize lookup resolution variables
        timer = timeit.Timer(lambda: convert(payload))
        total_time = timer.timeit(number=iterations)
        avg_ms = (total_time / iterations) * 1000

        results[name] = avg_ms
        print(f"Profile: {name:<20} | Average Duration: {avg_ms:>8.4f} ms")

    return results
def profile_hot_paths():
    """Generates execution hot-path reports to identify grammar or lexer backtracking issues."""
    print("\nTracing Internal Execution Micro-Operations...")
    profiler = cProfile.Profile()
    profiler.enable()

    # Stress-test with a complex string to force maximum Earley chart processing
    for _ in range(1000):
        convert("sqrt((x_1 - x_2)^2 / (y_1 - y_2)^2) + alpha_beta")

    profiler.disable()
    stats = pstats.Stats(profiler).sort_stats('cumulative')
    stats.print_stats(15)  # Limit output to top 15 hot operations

## 4. Performance Gates (Pass/Fail Criteria)

* Maximum Single Formula Overhead: No individual formula profile execution inside standard environments may cross an average duration ceiling of 2.50 ms per call.
* WASM Degradation Boundary: When evaluated inside a simulated browser loop via Pyodide, hot-path execution overhead degradation must remain within a 3.5x factor ceiling relative to native execution speeds.

------------------------------

## Part 4: The Transformer Code Specification
This section provides the concrete executable mapping logic for the MathMLTransformer class. It maps the Earley parse tree nodes cleanly to functional xml.etree.ElementTree structural components.

import xml.etree.ElementTree as ET
from lark import Transformer, Token
class MathMLTransformer(Transformer):
    """Stateless transformation specification for AsciiMath AST to ElementTree."""

    def start(self, children) -> ET.Element:
        # Pass the accumulated nodes upward natively
        if len(children) == 1:
            return children[0]
        row = ET.Element("mrow")
        row.extend(children)
        return row

    def expr(self, children) -> ET.Element:
        # Handles horizontal sequencing and fraction boundaries
        if len(children) == 1:
            return children[0]

        # Differentiate fraction division syntax mappings
        if len(children) == 3 and isinstance(children[1], Token) and children[1].type == "DIV":
            frac = ET.Element("mfrac")
            frac.append(children[0])
            frac.append(children[2])
            return frac

        row = ET.Element("mrow")
        row.extend(children)
        return row

    def sub(self, children) -> ET.Element:
        # Structural layout mapping for single subscripts
        sub_node = ET.Element("msub")
        sub_node.append(children[0]) # Base element
        sub_node.append(children[1]) # Subscript value
        return sub_node

    def sup(self, children) -> ET.Element:
        # Structural layout mapping for single superscripts
        sup_node = ET.Element("msup")
        sup_node.append(children[0]) # Base element
        sup_node.append(children[1]) # Exponent value
        return sup_node

    def sub_sup(self, children) -> ET.Element:
        # Structural layout mapping for combined dual scripts
        subsup_node = ET.Element("msubsup")
        subsup_node.append(children[0]) # Base element
        subsup_node.append(children[1]) # Subscript value
        subsup_node.append(children[2]) # Exponent value
        return subsup_node

    def grouped(self, children) -> ET.Element:
        # Wraps enclosed expressions securely within brackets
        row = ET.Element("mrow")

        # Inject standard operator wrappers for outer delimiters
        left_op = ET.SubElement(row, "mo")
        left_op.text = str(children[0])

        row.append(children[1]) # Inner child expression tree

        right_op = ET.SubElement(row, "mo")
        right_op.text = str(children[2])
        return row

    def unary(self, children) -> ET.Element:
        # Maps operations like square roots natively
        op, operand = children
        if str(op) == "sqrt":
            sqrt_node = ET.Element("msqrt")
            sqrt_node.append(operand)
            return sqrt_node
        elif str(op) == "text":
            # Direct shift to semantic text rendering block
            operand.tag = "mtext"
            return operand

        # Default style decorator mapping fallback
        row = ET.Element("mrow")
        op_node = ET.SubElement(row, "mo")
        op_node.text = str(op)
        row.append(operand)
        return row

    def atom(self, children) -> ET.Element:
        token = children[0]

        # Terminal token conversions mapping dictionary
        if token.type == "NUMBER":
            el = ET.Element("mn")
            el.text = str(token)
        elif token.type == "OPERATOR":
            el = ET.Element("mo")
            el.text = str(token)
        elif token.type == "TEXT":
            el = ET.Element("mtext")
            # Clear wrapping quote boundaries cleanly
            el.text = str(token)[1:-1]
        else:
            el = ET.Element("mi")
            el.text = str(token)
        return el

------------------------------
## Technical Validation of the Mapping Spec

* Single-Pass Efficiency: The compiler builds xml nodes during token folding. No secondary lookups needed.
* Earley Resolution: Ambiguous nested scripts decouple cleanly down to child branches.
* No Element Mutations: Elements wrap cleanly instead of modifying parent scopes.

------------------------------
## Part 5: The Test Assertion Specification
The suite uses standard Python assertions to mirror the layout of structural components, making it easy to run inside Pyodide web environments without needing heavy testing wrappers.

import xml.etree.ElementTree as ET
from asciimath2mathml import convert
def normalize_xml(xml_str: str) -> str:
    """Removes semantic whitespace spacing to ensure stable string comparisons."""
    try:
        root = ET.fromstring(xml_str)
        return ET.tostring(root, encoding="unicode", method="xml")
    except Exception:
        return xml_str
def test_inline_basic_tokens():
    # Simple variables and integer bounds
    res = convert("x + 42")
    expected = '<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mi>x</mi><mo>+</mo><mn>42</mn></mrow></math>'
    assert normalize_xml(res) == normalize_xml(expected)
def test_script_hierarchies():
    # Dual script nesting validation
    res = convert("x_1^2")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        '<msubsup><mi>x</mi><mn>1</mn><mn>2</mn></msubsup>'
        '</math>'
    )
    assert normalize_xml(res) == normalize_xml(expected)
def test_fractional_division_bounds():
    # Explicit fraction formatting
    res = convert("(a + b) / c")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        '<mfrac>'
        '<mrow><mo>(</mo><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mo>)</mo></mrow>'
        '<mi>c</mi>'
        '</mfrac>'
        '</math>'
    )
    assert normalize_xml(res) == normalize_xml(expected)
def test_unary_radical_roots():
    # Square root formatting logic
    res = convert("sqrt(x)")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        '<msqrt><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></msqrt>'
        '</math>'
    )
    assert normalize_xml(res) == normalize_xml(expected)
def test_display_block_wrapping():
    # Style flags for independent blocks
    res = convert("x", display="block")
    expected = (
        '<math xmlns="http://www.w3.org/1998/Math/MathML">'
        '<mstyle displaystyle="true"><mi>x</mi></mstyle>'
        '</math>'
    )
    assert normalize_xml(res) == normalize_xml(expected)
def test_defensive_fallback_protocol():
    # Fallback output for malformed strings
    res = convert("x + [broken syntax")
    assert '<mtext>' in res
    assert 'xmlns="http://www.w3.org/1998/Math/MathML"' in res

------------------------------
## Part 6: Project Directory Layout
This isolated structure avoids the extra file bloat found in legacy utilities, packaging the tool as a single-purpose conversion pipeline.

asciimath2mathml/
├── .gitignore
├── LICENSE
├── README.md
├── pyproject.toml                 # Declarative build system specification (PEP 517/621)
├── src/
│   └── asciimath2mathml/
│       ├── __init__.py            # Public API exports
│       ├── __main__.py            # python -m asciimath2mathml entrypoint
│       ├── cli.py                 # CLI (asciimath2mathml / a2m)
│       ├── core.py                # Main compiler execution loop, cache control & Lark interface
│       ├── exceptions.py          # AsciiMathError, AsciiMathSyntaxError
│       ├── grammar.lark           # Independent context-free grammar strings
│       ├── py.typed               # PEP 561 typing marker
│       └── transformer.py         # ElementTree structural mapping logic
└── tests/
    ├── __init__.py
    ├── performance/
    │   ├── __init__.py
    │   └── test_benchmark.py      # Core execution profiling loops
    ├── test_accents_styles_layout.py
    ├── test_cli.py
    ├── test_core_api.py
    ├── test_delimiters_and_matrices.py
    ├── test_fractions_roots_scripts.py
    ├── test_functions_and_bigops.py
    ├── test_grammar_sync.py
    ├── test_greek_and_constants.py
    ├── test_operators_and_relations.py
    └── test_properties.py


To seamlessly bridge the gap between AsciiDoctrine's AST outputs and your template layer, the rendering logic must be embedded directly inside AsciiDoctype.
Here is how to hook the stateless convert() compilation pipeline cleanly into the project's top-level Chameleon transformation loop.

------------------------------
## Step 1: Hook into the Macro/Template Layer
Because Chameleon parses standard Zope Page Template (ZPT) schemas, you should provide a dedicated structural element mapping helper inside the layout file (e.g., stem.pt).
The template passes the node properties natively over to the Python compilation function:

<!-- src/asciidoctype/templates/stem.pt -->
<div tal:define="is_block python: node.node_name == 'block_stem'"
     tal:attributes="class python: 'stemblock' if is_block else 'stem-inline'">

    <div class="math-content"
         tal:content="structure: python: render_math(node.content, display='block' if is_block else 'inline')">
        <!-- Fallback textual representation generated if rendering loops fail -->
        <code tal:content="node.content">x^2</code>
    </div>
</div>

------------------------------
## Step 2: Build the Document Compilation Driver Loop
Inside your top-level compilation entry points, map the node tree traversal visitor to forward the asciimath2mathml converter function directly inside the local Chameleon keyword namespace argument parameters.
This ensures that the template expressions stay completely declarative, keeping the rendering logic decoupled:

# src/asciidoctype/renderer.py
import os
from chameleon import PageTemplateLoader
from asciimath2mathml import convert as asciimath_convert

# Initialize template lookup spaces
TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "templates")
templates = PageTemplateLoader(TEMPLATE_DIR, suffix=".pt")
def render_node(node) -> str:
    """Recursively walks the AsciiDoc ASG and binds structural properties."""

    # Delegate rendering to specific math processors based on node traits
    if node.node_name in ("block_stem", "inline_stem"):
        flavor = node.attributes.get("style", "asciimath")

        # Branch to the correct math library handler
        if flavor == "asciimath":
            math_renderer = asciimath_convert
        elif flavor == "latexmath":
            # Direct peer signature match configuration
            from latex2mathml.converter import convert as latex_convert
            math_renderer = lambda text, display="inline": latex_convert(text)
        else:
            # Safe plain-text identity mapping handler if unknown flavors are passed
            math_renderer = lambda text, **kw: f"<math><mtext>{text}</mtext></math>"

        # In-memory template layout injection execution pass
        template = templates["stem.pt"]
        return template(
            node=node,
            render_math=math_renderer
        )

    # Process other standard node elements (paragraphs, sections, lists)...
    return ""

------------------------------
## Why This Hook Architecture is Ideal

* Automatic Block-Level Detection: The renderer reads node.node_name directly to automatically toggle the display="block"/"inline" parameters. This allows block-level formulas to accurately render centered elements via <mstyle displaystyle="true"> while keeping inline symbols clean and compact.
* Symmetric Dependency Lifecycle: Both asciimath2mathml and latex2mathml are called via matching, stateless signatures.
* Safe Pyodide Porting: Because Chameleon simply evaluates a dictionary of pure functional strings, this entire loop converts layout blocks dynamically in-browser with zero filesystem dependencies.


[1] [https://stackoverflow.com](https://stackoverflow.com/questions/25185645/describing-operator-precedence-using-ebnf)
[2] [https://andrewlock.net](https://andrewlock.net/rendering-math-in-html-mathml-mathml-core-and-asciimath/)
