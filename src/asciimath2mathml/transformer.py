"""ElementTree structural mapping logic for MathML generation."""

import xml.etree.ElementTree as ET

from lark import Transformer, Token


class MathMLTransformer(Transformer):
    """Stateless transformation specification for AsciiMath AST to ElementTree."""

    def start(self, children):
        """Pass the accumulated nodes upward natively."""
        # Filter out any non-Element children (shouldn't happen at top level)
        elements = [c for c in children if hasattr(c, 'tag')]
        if len(elements) == 1:
            return elements[0]
        row = ET.Element("mrow")
        row.extend(elements)
        return row

    def expr(self, children):
        """Handles horizontal sequencing and fraction boundaries."""
        # Filter to only Elements
        elements = [c for c in children if hasattr(c, 'tag')]
        
        if len(elements) == 1:
            return elements[0]

        # Differentiate fraction division syntax mappings
        # Check if there's a DIV token among the original children
        div_tokens = [c for c in children if isinstance(c, Token) and c.type == "DIV"]
        if len(div_tokens) > 0 and len(elements) >= 2:
            # Division: first element is numerator, last is denominator
            frac = ET.Element("mfrac")
            frac.append(elements[0])
            frac.append(elements[-1])
            return frac

        row = ET.Element("mrow")
        row.extend(elements)
        return row

    def inter_expr(self, children):
        """Pass through the single expression or handle subscript/superscript."""
        elements = [c for c in children if hasattr(c, 'tag')]
        if len(elements) == 1:
            return elements[0]
        # For sub/sup combinations that got flattened, wrap in mrow
        row = ET.Element("mrow")
        row.extend(elements)
        return row

    def simple_expr(self, children):
        """Pass through single expressions."""
        elements = [c for c in children if hasattr(c, 'tag')]
        if len(elements) == 1:
            return elements[0]
        # Multiple elements - wrap in mrow
        row = ET.Element("mrow")
        row.extend(elements)
        return row

    def sub(self, children):
        """Structural layout mapping for single subscripts."""
        # Filter out SUB token - children are [atom, SUB, atom]
        atoms = [c for c in children if not isinstance(c, Token) or (c.type != "SUB" and c.type != "SUP")]
        
        # Check if base is a large operator or lim (uses munder for subscript)
        base = atoms[0]
        is_large_op = False
        if hasattr(base, 'tag') and base.tag == "mo":
            op_text = base.text if base.text else ""
            is_large_op = op_text in ["lim", "⋂", "⋃", "⋀", "⋁"]
        
        if is_large_op:
            # Use munder for large operators and lim
            sub_node = ET.Element("munder")
            sub_node.append(atoms[0])  # Operator
            sub_node.append(atoms[1])  # Limit (under)
        else:
            # Use msub for regular expressions
            sub_node = ET.Element("msub")
            sub_node.append(atoms[0])  # Base element
            sub_node.append(atoms[1])  # Subscript value
        
        return sub_node

    def sup(self, children):
        """Structural layout mapping for single superscripts."""
        # Filter out SUP token - children are [atom, SUP, atom]
        atoms = [c for c in children if not isinstance(c, Token) or (c.type != "SUB" and c.type != "SUP")]
        sup_node = ET.Element("msup")
        sup_node.append(atoms[0])  # Base element
        sup_node.append(atoms[1])  # Exponent value
        return sup_node

    def sub_sup(self, children):
        """Structural layout mapping for combined dual scripts."""
        # Filter out SUB/SUP tokens - children are [atom, SUB, atom, SUP, atom]
        atoms = [c for c in children if not isinstance(c, Token) or (c.type != "SUB" and c.type != "SUP")]
        
        # Check if base is a large operator (sum, prod, int, oint, lim, iint, iiint, big operators)
        base = atoms[0]
        is_large_op = False
        if hasattr(base, 'tag') and base.tag == "mo":
            op_text = base.text if base.text else ""
            is_large_op = op_text in ["∑", "∏", "∫", "∮", "lim", "∬", "∭", "⋂", "⋃", "⋀", "⋁"]
        
        if is_large_op:
            # Use munderover for large operators
            subsup_node = ET.Element("munderover")
            subsup_node.append(atoms[0])  # Operator
            subsup_node.append(atoms[1])  # Lower limit (under)
            subsup_node.append(atoms[2])  # Upper limit (over)
        else:
            # Use msubsup for regular expressions
            subsup_node = ET.Element("msubsup")
            subsup_node.append(atoms[0])  # Base element
            subsup_node.append(atoms[1])  # Subscript value
            subsup_node.append(atoms[2])  # Exponent value
        
        return subsup_node

    def grouped(self, children):
        """Wraps enclosed expressions securely within brackets.

        children layout after transformation:
          [str (left), ET.Element (expr), str (right)]
        The bracket strings come from the left_bracket / right_bracket methods.
        """
        row = ET.Element("mrow")

        # Separate bracket strings from the inner ET.Element
        bracket_strings = [c for c in children if isinstance(c, str)]
        inner_expr = next((c for c in children if hasattr(c, "tag")), None)

        left_b = bracket_strings[0] if bracket_strings else "("
        right_b = bracket_strings[1] if len(bracket_strings) > 1 else ")"

        # Map AsciiMath bracket notation to Unicode/invisible display glyphs
        left_display = {
            "(:": "⟨",
            "{:": "",
            "|__": "⌊",
            "|~":  "⌈",
        }.get(left_b, left_b)
        right_display = {
            ":)": "⟩",
            ":}": "",
            "__|": "⌋",
            "~|":  "⌉",
        }.get(right_b, right_b)

        if left_display:
            left_op = ET.SubElement(row, "mo")
            left_op.text = left_display

        if inner_expr is not None:
            row.append(inner_expr)

        if right_display:
            right_op = ET.SubElement(row, "mo")
            right_op.text = right_display

        return row

    def left_bracket(self, children):
        """Return the matched left-bracket string for use by grouped()."""
        return str(children[0])

    def right_bracket(self, children):
        """Return the matched right-bracket string for use by grouped()."""
        return str(children[0])

    # ── Symmetric fences ─────────────────────────────────────────────────────

    def abs_val(self, children):
        """Maps |expr| to <mrow><mo>|</mo>...<mo>|</mo></mrow>."""
        mrow = ET.Element("mrow")
        bar_l = ET.SubElement(mrow, "mo")
        bar_l.text = "|"
        inner = next((c for c in children if hasattr(c, "tag")), None)
        if inner is not None:
            mrow.append(inner)
        bar_r = ET.SubElement(mrow, "mo")
        bar_r.text = "|"
        return mrow

    def norm(self, children):
        """Maps ||expr|| to <mrow><mo>∥</mo>...<mo>∥</mo></mrow>."""
        mrow = ET.Element("mrow")
        norm_l = ET.SubElement(mrow, "mo")
        norm_l.text = "∥"
        inner = next((c for c in children if hasattr(c, "tag")), None)
        if inner is not None:
            mrow.append(inner)
        norm_r = ET.SubElement(mrow, "mo")
        norm_r.text = "∥"
        return mrow

    # ── Matrix variant helpers ────────────────────────────────────────────────

    def _build_matrix(self, children, left_fence: str, right_fence: str):
        """Shared helper: assemble <mrow> fence + <mtable> + fence."""
        # The rows result (mtr or list[mtr]) is the first non-Token child
        non_tokens = [c for c in children if not isinstance(c, Token)]
        rows_result = non_tokens[0] if non_tokens else None

        wrapper = ET.Element("mrow")
        left_mo = ET.SubElement(wrapper, "mo")
        left_mo.text = left_fence

        mtable = ET.SubElement(wrapper, "mtable")

        if rows_result is not None:
            if hasattr(rows_result, "tag") and rows_result.tag == "mtr":
                mtable.append(rows_result)
            elif isinstance(rows_result, list):
                for row in rows_result:
                    if hasattr(row, "tag"):
                        mtable.append(row)

        right_mo = ET.SubElement(wrapper, "mo")
        right_mo.text = right_fence

        return wrapper

    def _build_matrix_row(self, children):
        """Shared helper: build an <mtr> element from row children."""
        mtr = ET.Element("mtr")
        non_tokens = [c for c in children if not isinstance(c, Token)]
        elements_node = non_tokens[0] if non_tokens else None

        if elements_node is None:
            return mtr
        if isinstance(elements_node, list):
            for elem in elements_node:
                if hasattr(elem, "tag"):
                    mtd = ET.SubElement(mtr, "mtd")
                    mtd.append(elem)
        elif hasattr(elements_node, "tag"):
            mtd = ET.SubElement(mtr, "mtd")
            mtd.append(elements_node)

        return mtr

    # ── pmatrix – ((a,b),(c,d)) ───────────────────────────────────────────────

    def pmatrix(self, children):
        """Transforms ((a,b),(c,d)) into a parenthesized MathML mtable."""
        return self._build_matrix(children, "(", ")")

    def pmatrix_rows(self, children):
        """Collects pmatrix rows into a list of mtr elements."""
        return [c for c in children if hasattr(c, "tag") and c.tag == "mtr"]

    def pmatrix_row(self, children):
        """Transforms a single pmatrix row ((...)) into mtr."""
        return self._build_matrix_row(children)

    # ── b_matrix – {{a,b},{c,d}} ──────────────────────────────────────────────

    def b_matrix(self, children):
        """Transforms {{a,b},{c,d}} into a brace-fenced MathML mtable."""
        return self._build_matrix(children, "{", "}")

    def b_matrix_rows(self, children):
        """Collects b_matrix rows into a list of mtr elements."""
        return [c for c in children if hasattr(c, "tag") and c.tag == "mtr"]

    def b_matrix_row(self, children):
        """Transforms a single b_matrix row ({...}) into mtr."""
        return self._build_matrix_row(children)

    # ── vmatrix – |[a,b],[c,d]|  or  |(a,b),(c,d)| ──────────────────────────

    def vmatrix(self, children):
        """Transforms |rows| into a bar-fenced MathML mtable."""
        return self._build_matrix(children, "|", "|")

    def vmatrix_rows(self, children):
        """Collects vmatrix rows into a list of mtr elements."""
        return [c for c in children if hasattr(c, "tag") and c.tag == "mtr"]

    def vmatrix_row(self, children):
        """Transforms a single vmatrix row ([...] or (...)) into mtr."""
        return self._build_matrix_row(children)

    # ── Existing matrix (bmatrix: [[a,b],[c,d]]) ─────────────────────────────

    def matrix(self, children):
        """Transforms matrix notation into MathML mtable."""
        # With keep_all_tokens=True the "[" and "]" bracket tokens are included;
        # filter them out and take the first non-Token child (the matrix_rows result).
        non_tokens = [c for c in children if not isinstance(c, Token)]
        matrix_rows_node = non_tokens[0] if non_tokens else None

        # Create wrapper mrow with brackets
        wrapper = ET.Element("mrow")

        # Left bracket
        left_bracket = ET.SubElement(wrapper, "mo")
        left_bracket.text = "["

        # Create mtable
        mtable = ET.SubElement(wrapper, "mtable")

        # matrix_rows_node contains list of row elements
        if matrix_rows_node is not None:
            if hasattr(matrix_rows_node, 'tag') and matrix_rows_node.tag == "mtr":
                # Single row
                mtable.append(matrix_rows_node)
            elif isinstance(matrix_rows_node, list):
                # Multiple rows
                for row in matrix_rows_node:
                    if hasattr(row, 'tag'):
                        mtable.append(row)

        # Right bracket
        right_bracket = ET.SubElement(wrapper, "mo")
        right_bracket.text = "]"

        return wrapper

    def matrix_rows(self, children):
        """Collects matrix rows."""
        # Filter to get only mtr elements
        rows = [c for c in children if hasattr(c, 'tag') and c.tag == "mtr"]
        if len(rows) == 1:
            return rows[0]
        return rows

    def matrix_row(self, children):
        """Transforms a single matrix row into mtr."""
        mtr = ET.Element("mtr")

        # Filter out bracket Tokens kept by keep_all_tokens=True
        non_tokens = [c for c in children if not isinstance(c, Token)]
        elements_node = non_tokens[0] if non_tokens else None

        if elements_node is None:
            return mtr
        if isinstance(elements_node, list):
            for elem in elements_node:
                if hasattr(elem, 'tag'):
                    mtd = ET.SubElement(mtr, "mtd")
                    mtd.append(elem)
        elif hasattr(elements_node, 'tag'):
            # Single element
            mtd = ET.SubElement(mtr, "mtd")
            mtd.append(elements_node)

        return mtr

    def matrix_elements(self, children):
        """Collects elements within a matrix row."""
        # Filter to Elements only
        elements = [c for c in children if hasattr(c, 'tag')]
        if len(elements) == 1:
            return elements[0]
        return elements

    def unary(self, children):
        """Maps operations like square roots natively."""
        op, operand = children
        if str(op) == "sqrt":
            sqrt_node = ET.Element("msqrt")
            sqrt_node.append(operand)
            return sqrt_node
        elif str(op) == "text":
            # Direct shift to semantic text rendering block
            operand.tag = "mtext"
            return operand

        # Absolute value, norm, floor, and ceil functional forms
        op_str = str(op)
        if op_str == "abs":
            mrow = ET.Element("mrow")
            bar_l = ET.SubElement(mrow, "mo")
            bar_l.text = "|"
            mrow.append(operand)
            bar_r = ET.SubElement(mrow, "mo")
            bar_r.text = "|"
            return mrow
        elif op_str == "norm":
            mrow = ET.Element("mrow")
            norm_l = ET.SubElement(mrow, "mo")
            norm_l.text = "∥"
            mrow.append(operand)
            norm_r = ET.SubElement(mrow, "mo")
            norm_r.text = "∥"
            return mrow
        elif op_str == "floor":
            mrow = ET.Element("mrow")
            floor_l = ET.SubElement(mrow, "mo")
            floor_l.text = "⌊"
            mrow.append(operand)
            floor_r = ET.SubElement(mrow, "mo")
            floor_r.text = "⌋"
            return mrow
        elif op_str == "ceil":
            mrow = ET.Element("mrow")
            ceil_l = ET.SubElement(mrow, "mo")
            ceil_l.text = "⌈"
            mrow.append(operand)
            ceil_r = ET.SubElement(mrow, "mo")
            ceil_r.text = "⌉"
            return mrow

        # Accent operators: use mover (over) or munder (under)
        accent_map = {
            "hat": "̂",
            "bar": "̄",
            "vec": "⃗",
            "tilde": "̃",
            "dot": "̇",
            "ddot": "̈",
        }
        if op_str in accent_map:
            mover = ET.Element("mover")
            mover.append(operand)
            accent = ET.SubElement(mover, "mo")
            accent.text = accent_map[op_str]
            return mover
        elif op_str == "ul":
            # Underline uses munder
            munder = ET.Element("munder")
            munder.append(operand)
            accent = ET.SubElement(munder, "mo")
            accent.text = "̱"
            return munder

        # Tier 4.2 Braces and arcs
        if op_str in ("ubrace", "underbrace"):
            munder = ET.Element("munder")
            munder.append(operand)
            bracket = ET.SubElement(munder, "mo")
            bracket.text = "⏟"
            return munder
        elif op_str in ("obrace", "overbrace"):
            mover = ET.Element("mover")
            mover.append(operand)
            bracket = ET.SubElement(mover, "mo")
            bracket.text = "⏞"
            return mover
        elif op_str in ("overarc", "overparen"):
            mover = ET.Element("mover")
            mover.append(operand)
            arc = ET.SubElement(mover, "mo")
            arc.text = "⌒"
            return mover

        # Tier 4.3 Enclosures
        if op_str == "cancel":
            menclose = ET.Element("menclose", notation="updiagonalstrike")
            menclose.append(operand)
            return menclose

        # Font style operators → <mstyle mathvariant="...">
        style_map = {
            "bb": "bold",
            "bbb": "double-struck",
            "cc": "script",
            "tt": "monospace",
            "fr": "fraktur",
            "rm": "normal",
            "sf": "sans-serif",
            "mathbf": "bold",
            "mathbb": "double-struck",
            "mathcal": "script",
            "mathtt": "monospace",
            "mathfrak": "fraktur",
            "mathsf": "sans-serif",
        }
        if op_str in style_map:
            mstyle = ET.Element("mstyle", mathvariant=style_map[op_str])
            mstyle.append(operand)
            return mstyle

        # Unrecognised operator — fall back to mrow wrapper
        row = ET.Element("mrow")
        op_node = ET.SubElement(row, "mo")
        op_node.text = str(op)
        row.append(operand)
        return row

    def _extract_color(self, node) -> str:
        """Extract color value string from operand node."""
        if hasattr(node, "tag"):
            if node.tag in ("mi", "mtext") and node.text:
                return node.text.strip("\"' ")
            for elem in node.iter():
                if elem.tag in ("mi", "mtext") and elem.text:
                    return elem.text.strip("\"' ")
            texts = [
                elem.text
                for elem in node.iter()
                if elem.text and elem.text not in ("(", ")", "{", "}", "[", "]", "⟨", "⟩", "⌊", "⌋", "⌈", "⌉")
            ]
            if texts:
                return "".join(texts).strip("\"' ")
        return str(node).strip("\"' ")

    def binary(self, children):
        """Handles binary operations like frac and root."""
        op = str(children[0])
        
        if op == "frac":
            frac = ET.Element("mfrac")
            frac.append(children[1])
            frac.append(children[2])
            return frac
        elif op == "root":
            root = ET.Element("mroot")
            root.append(children[1])  # radicand
            root.append(children[2])  # index
            return root
        elif op == "stackrel":
            mrow = ET.Element("mrow")
            mrow.append(children[1])
            mrow.append(children[2])
            return mrow
        elif op == "overset":
            # overset(top)(base) -> <mover><base><top></mover>
            mover = ET.Element("mover")
            mover.append(children[2])  # base
            mover.append(children[1])  # top
            return mover
        elif op == "underset":
            # underset(bottom)(base) -> <munder><base><bottom></munder>
            munder = ET.Element("munder")
            munder.append(children[2])  # base
            munder.append(children[1])  # bottom
            return munder
        elif op == "color":
            # color(color_name)(expr) -> <mstyle mathcolor="color_name"><expr></mstyle>
            color_val = self._extract_color(children[1])
            mstyle = ET.Element("mstyle", mathcolor=color_val)
            mstyle.append(children[2])
            return mstyle
        
        # Fallback
        row = ET.Element("mrow")
        op_node = ET.SubElement(row, "mo")
        op_node.text = op
        row.append(children[1])
        row.append(children[2])
        return row

    def atom(self, children):
        """Terminal token conversions mapping dictionary."""
        # Handle IDENTIFIER followed by PRIME (f', f'', etc.)
        if len(children) == 2 and children[1].type == "PRIME":
            base = children[0]
            prime = children[1]
            prime_text = str(prime)
            prime_count = len(prime_text)
            # Map prime count to Unicode
            prime_map = {1: "′", 2: "″", 3: "‴"}
            prime_symbol = prime_map.get(prime_count, "′" * prime_count)
            # Use msup for superscript prime
            msup = ET.Element("msup")
            base_el = ET.Element("mi")
            base_el.text = str(base)
            msup.append(base_el)
            prime_el = ET.Element("mo")
            prime_el.text = prime_symbol
            msup.append(prime_el)
            return msup

        token = children[0]

        if token.type == "NUMBER":
            el = ET.Element("mn")
            el.text = str(token)
        elif token.type == "PRIME":
            # Standalone prime
            el = ET.Element("mo")
            el.text = "′"
        elif token.type == "OPERATOR":
            el = ET.Element("mo")
            op_text = str(token)
            # Map asciimath shorthand to Unicode symbols
            symbol_map = {
                "oo": "∞",
                "->": "→",
                "=>": "⇒",
                "<-": "←",
                "|->": "↦",
                "<->": "↔",
                "<=>": "⇔",
                "xx": "×",
                "-:": "÷",
                "~~": "≈",
                "-=": "≡",
                "+-": "±",
                "-+": "∓",
                "><": "⋄",
                "and": "∧",
                "or": "∨",
                "not": "¬",
                "AA": "∀",
                "EE": "∃",
                "del": "∂",
                "grad": "∇",
                "in": "∈",
                "!in": "∉",
                "notin": "∉",
                "ni": "∋",
                "sub": "⊂",
                "sup": "⊃",
                "sube": "⊆",
                "supe": "⊇",
                "nn": "∩",
                "uu": "∪",
                "cap": "∩",
                "cup": "∪",
                "emptyset": "∅",
                "prop": "∝",
                # Comparison & misc operators
                "<<": "≪",
                ">>": "≫",
                "cdot": "⋅",
                "uarr": "↑",
                "darr": "↓",
                "!EE": "∄",
                "\\\\": "∖",  # set difference (two backslashes in input)
                # Double-arrow aliases (lArr / Leftarrow family)
                "lArr":        "⇐",
                "Leftarrow":   "⇐",
                "rArr":        "⇒",
                "Rightarrow":  "⇒",
                "uArr":        "⇑",
                "Uparrow":     "⇑",
                "dArr":        "⇓",
                "Downarrow":   "⇓",
                "hArr":        "⇔",
                "Leftrightarrow": "⇔",
                # Tier 1.1 relational & binary operators
                "!=": "≠",
                "~=": "≅",
                "-<": "≺",
                ">-": "≻",
                "-<=": "⪯",
                ">-=": "⪰",
                "mlt": "≪",
                "mgt": "≫",
                "o+": "⊕",
                "ox": "⊗",
                "o.": "⊙",
                "@": "∘",
                "^^": "∧",
                "vv": "∨",
                "_|_": "⊥",
                "TT": "⊤",
                "**": "∗",
                "***": "⋆",
                # Tier 1.2 ellipses, constants & geometric shapes
                "cdots": "⋯",
                "vdots": "⋮",
                "ddots": "⋱",
                "aleph": "ℵ",
                "diamond": "◇",
                "square": "□",
                # Tier 1.4 Standard TeX command aliases
                "times": "×",
                "div": "÷",
                "pm": "±",
                "ne": "≠",
                "le": "≤",
                "ge": "≥",
                "lt": "<",
                "gt": ">",
                "infty": "∞",
                "partial": "∂",
                "nabla": "∇",
                "forall": "∀",
                "exists": "∃",
                "neg": "¬",
                "implies": "⇒",
                "iff": "⇔",
                "therefore": "∴",
                "because": "∵",
                "subset": "⊂",
                "supset": "⊃",
                "subseteq": "⊆",
                "supseteq": "⊇",
                # Tier 2.1 Arrow aliases & variants
                "rarr": "→",
                "larr": "←",
                "harr": "↔",
                ">->": "↣",
                "->>": "↠",
                ">->>": "⤖",
                # Tier 2.2 Turnstiles, semidirect & geometry
                "|--": "⊢",
                "|==": "⊨",
                "|><": "⋉",
                "><|": "⋊",
                "|><|": "⋈",
                "/_": "∠",
                "/_\\": "△",
                "frown": "⌢",
                # Tier 3.2 N-ary Big Operators
                "nnn": "⋂",
                "bigcap": "⋂",
                "uuu": "⋃",
                "bigcup": "⋃",
                "^^^": "⋀",
                "bigwedge": "⋀",
                "vvv": "⋁",
                "bigvee": "⋁",
                # AsciiMath.org TeX alternative aliases
                # Logic/Lattice
                "bot": "⊥",
                "top": "⊤",
                "vdash": "⊢",
                "models": "⊨",
                "wedge": "∧",
                "vee": "∨",
                # Binary & Relational
                "circ": "∘",
                "oplus": "⊕",
                "otimes": "⊗",
                "odot": "⊙",
                "ltimes": "⋉",
                "rtimes": "⋊",
                "bowtie": "⋈",
                "approx": "≈",
                "cong": "≅",
                "equiv": "≡",
                "propto": "∝",
                "prec": "≺",
                "succ": "≻",
                "preceq": "⪯",
                "succeq": "⪰",
                "ast": "∗",
                "star": "⋆",
                "triangle": "△",
                # Arrows
                "rightarrow": "→",
                "leftarrow": "←",
                "leftrightarrow": "↔",
                "uparrow": "↑",
                "downarrow": "↓",
                "gets": "←",
                "rightarrowtail": "↣",
                "twoheadrightarrow": "↠",
                "twoheadrightarrowtail": "⤖",
            }
            el.text = symbol_map.get(op_text, op_text)
        elif token.type == "EMPTYSET_SLASH":
            el = ET.Element("mo")
            el.text = "∅"
        elif token.type == "SET_DIFF":
            # Set difference operator (two backslashes): standalone named terminal
            el = ET.Element("mo")
            el.text = "∖"
        elif token.type == "TEXT":
            el = ET.Element("mtext")
            # Clear wrapping quote boundaries cleanly
            el.text = str(token)[1:-1]
        else:
            # IDENTIFIER - check if it's a large operator or special symbol
            token_str = str(token)
            if token_str == "sum":
                el = ET.Element("mo")
                el.text = "∑"
            elif token_str == "prod":
                el = ET.Element("mo")
                el.text = "∏"
            elif token_str == "int":
                el = ET.Element("mo")
                el.text = "∫"
            elif token_str == "oint":
                el = ET.Element("mo")
                el.text = "∮"
            elif token_str == "lim":
                el = ET.Element("mo")
                el.text = "lim"
            elif token_str == "iint":
                el = ET.Element("mo")
                el.text = "∬"
            elif token_str == "iiint":
                el = ET.Element("mo")
                el.text = "∭"
            else:
                el = ET.Element("mi")
                special_ident_map = {
                    # Tier 1.2 Blackboard bold number sets
                    "CC": "ℂ",
                    "NN": "ℕ",
                    "QQ": "ℚ",
                    "RR": "ℝ",
                    "ZZ": "ℤ",
                    # Tier 1.3 Greek symbol variants
                    "varepsilon": "ɛ",
                    "vartheta": "ϑ",
                    "varphi": "ϕ",
                }
                el.text = special_ident_map.get(token_str, token_str)
            # Map special identifier symbols to Unicode
            if el.text == "oo":
                el.tag = "mo"
                el.text = "∞"
        return el