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
        
        # Check if base is lim operator (uses munder for subscript)
        base = atoms[0]
        is_lim = False
        if hasattr(base, 'tag') and base.tag == "mo":
            op_text = base.text if base.text else ""
            is_lim = op_text == "lim"
        
        if is_lim:
            # Use munder for lim operator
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
        
        # Check if base is a large operator (sum, prod, int, lim)
        base = atoms[0]
        is_large_op = False
        if hasattr(base, 'tag') and base.tag == "mo":
            op_text = base.text if base.text else ""
            is_large_op = op_text in ["∑", "∏", "∫", "∮", "lim"]
        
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
        """Wraps enclosed expressions securely within brackets."""
        row = ET.Element("mrow")

        # Get the brackets and inner expression (children now have expr transformed)
        left_bracket = "("
        right_bracket = ")"
        inner_expr = None

        for c in children:
            if isinstance(c, Token):
                if c.type == "LEFT_BRACKET":
                    left_bracket = str(c)
                elif c.type == "RIGHT_BRACKET":
                    right_bracket = str(c)
            elif hasattr(c, 'tag'):  # It's an Element
                inner_expr = c

        # Inject standard operator wrappers for outer delimiters
        left_op = ET.SubElement(row, "mo")
        left_op.text = left_bracket

        if inner_expr is not None:
            row.append(inner_expr)

        right_op = ET.SubElement(row, "mo")
        right_op.text = right_bracket

        return row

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

        # Accent operators: use mover (over) or munder (under)
        accent_map = {
            "hat": "̂",
            "bar": "̄",
            "vec": "⃗",
            "tilde": "̃",
            "dot": "̇",
            "ddot": "̈",
        }
        op_str = str(op)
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

        # Default style decorator mapping fallback
        row = ET.Element("mrow")
        op_node = ET.SubElement(row, "mo")
        op_node.text = str(op)
        row.append(operand)
        return row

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
        
        # Fallback
        row = ET.Element("mrow")
        op_node = ET.SubElement(row, "mo")
        op_node.text = op
        row.append(children[1])
        row.append(children[2])
        return row

    def matrix(self, children):
        """Transforms matrix notation into MathML mtable."""
        # children[0] is the matrix_rows node
        matrix_rows_node = children[0]
        
        # Create wrapper mrow with brackets
        wrapper = ET.Element("mrow")
        
        # Left bracket
        left_bracket = ET.SubElement(wrapper, "mo")
        left_bracket.text = "["
        
        # Create mtable
        mtable = ET.SubElement(wrapper, "mtable")
        
        # matrix_rows_node contains list of row elements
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
        # children[0] is matrix_elements
        mtr = ET.Element("mtr")
        
        elements_node = children[0]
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
            }
            el.text = symbol_map.get(op_text, op_text)
        elif token.type == "TEXT":
            el = ET.Element("mtext")
            # Clear wrapping quote boundaries cleanly
            el.text = str(token)[1:-1]
        else:
            # IDENTIFIER - check if it's a large operator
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
            else:
                el = ET.Element("mi")
                el.text = token_str
            # Map special identifier symbols to Unicode
            if el.text == "oo":
                el.tag = "mo"
                el.text = "∞"
        return el