"""ElementTree structural mapping logic for MathML generation."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from types import MappingProxyType

from lark import Token, Transformer

__all__ = ["MathMLTransformer"]

_ScriptSpec = tuple[str, list[ET.Element]]
_Child = ET.Element | Token | str | list[ET.Element] | _ScriptSpec

_TEXT_ESCAPE_RE = re.compile(r'\\(["\\])')

_LEFT_BRACKET_MAP: MappingProxyType[str, str] = MappingProxyType(
    {
        "(:": "⟨",
        "{:": "",
        "|__": "⌊",
        "|~": "⌈",
    }
)

_RIGHT_BRACKET_MAP: MappingProxyType[str, str] = MappingProxyType(
    {
        ":)": "⟩",
        ":}": "",
        "__|": "⌋",
        "~|": "⌉",
    }
)

_SYMMETRIC_ROW_BRACKETS: frozenset[tuple[str, str]] = frozenset(
    {("(", ")"), ("[", "]"), ("{", "}")}
)

_ACCENT_MAP: MappingProxyType[str, str] = MappingProxyType(
    {
        "hat": "̂",
        "bar": "̄",
        "vec": "⃗",
        "tilde": "̃",
        "dot": "̇",
        "ddot": "̈",
    }
)

_STYLE_MAP: MappingProxyType[str, str] = MappingProxyType(
    {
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
)

_PRIME_MAP: MappingProxyType[int, str] = MappingProxyType({1: "′", 2: "″", 3: "‴"})

_SPACE_MAP: MappingProxyType[str, str] = MappingProxyType(
    {
        "quad": "1em",
        "qquad": "2em",
    }
)

_LARGE_OP_IDENT_MAP: MappingProxyType[str, str] = MappingProxyType(
    {
        "sum": "∑",
        "prod": "∏",
        "int": "∫",
        "oint": "∮",
        "iint": "∬",
        "iiint": "∭",
        "lim": "lim",
        "min": "min",
        "max": "max",
        "inf": "inf",
        "lub": "lub",
        "glb": "glb",
    }
)

_SYMBOL_MAP: MappingProxyType[str, str] = MappingProxyType(
    {
        "oo": "∞",
        "//": "/",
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
        "<<": "≪",
        ">>": "≫",
        "cdot": "⋅",
        "uarr": "↑",
        "darr": "↓",
        "!EE": "∄",
        "lArr": "⇐",
        "Leftarrow": "⇐",
        "rArr": "⇒",
        "Rightarrow": "⇒",
        "uArr": "⇑",
        "Uparrow": "⇑",
        "dArr": "⇓",
        "Downarrow": "⇓",
        "hArr": "⇔",
        "Leftrightarrow": "⇔",
        "!=": "≠",
        "~=": "≅",
        "-<": "≺",
        ">-": "≻",
        "-<=": "⪯",
        ">-=": "⪰",
        "mlt": "≪",
        "mgt": "≫",
        "o+": "⊕",
        "o-": "⊖",
        "ox": "⊗",
        "o.": "⊙",
        "@": "∘",
        "^^": "∧",
        "vv": "∨",
        "_|_": "⊥",
        "TT": "⊤",
        "**": "∗",
        "***": "⋆",
        "cdots": "⋯",
        "vdots": "⋮",
        "ddots": "⋱",
        "aleph": "ℵ",
        "hbar": "ℏ",
        "dag": "†",
        "ddag": "‡",
        ":.": "∴",
        ":'": "∵",
        "diamond": "◇",
        "square": "□",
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
        "rarr": "→",
        "larr": "←",
        "harr": "↔",
        ">->": "↣",
        "->>": "↠",
        ">->>": "⤖",
        "|--": "⊢",
        "|==": "⊨",
        "|><": "⋉",
        "><|": "⋊",
        "|><|": "⋈",
        "/_": "∠",
        "/_\\": "△",
        "frown": "⌢",
        "nnn": "⋂",
        "bigcap": "⋂",
        "uuu": "⋃",
        "bigcup": "⋃",
        "^^^": "⋀",
        "bigwedge": "⋀",
        "vvv": "⋁",
        "bigvee": "⋁",
        "bot": "⊥",
        "top": "⊤",
        "vdash": "⊢",
        "models": "⊨",
        "wedge": "∧",
        "vee": "∨",
        "circ": "∘",
        "oplus": "⊕",
        "ominus": "⊖",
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
)

_SPECIAL_IDENT_MAP: MappingProxyType[str, str] = MappingProxyType(
    {
        "CC": "ℂ",
        "NN": "ℕ",
        "QQ": "ℚ",
        "RR": "ℝ",
        "ZZ": "ℤ",
        "alpha": "α",
        "beta": "β",
        "gamma": "γ",
        "delta": "δ",
        "epsilon": "ε",
        "varepsilon": "ɛ",
        "zeta": "ζ",
        "eta": "η",
        "theta": "θ",
        "vartheta": "ϑ",
        "iota": "ι",
        "kappa": "κ",
        "lambda": "λ",
        "mu": "μ",
        "nu": "ν",
        "xi": "ξ",
        "pi": "π",
        "rho": "ρ",
        "sigma": "σ",
        "tau": "τ",
        "upsilon": "υ",
        "phi": "φ",
        "varphi": "ϕ",
        "chi": "χ",
        "psi": "ψ",
        "omega": "ω",
        "Gamma": "Γ",
        "Delta": "Δ",
        "Theta": "Θ",
        "Lambda": "Λ",
        "Xi": "Ξ",
        "Pi": "Π",
        "Sigma": "Σ",
        "Phi": "Φ",
        "Psi": "Ψ",
        "Omega": "Ω",
    }
)


def _prime_mo(prime_token: Token | str) -> ET.Element:
    prime_text = str(prime_token)
    count = len(prime_text)
    el = ET.Element("mo")
    el.text = _PRIME_MAP.get(count, "′" * count)
    return el


def _pack_elements(items: list[ET.Element]) -> ET.Element:
    if len(items) == 1:
        return items[0]
    row = ET.Element("mrow")
    row.extend(items)
    return row


def _build_text_element(raw_text: str) -> ET.Element:
    """Build `<mtext>`, emitting `<mspace width="1ex"/>` for outer spaces per AsciiMath."""
    if not raw_text:
        el = ET.Element("mtext")
        el.text = ""
        return el
    has_leading = raw_text.startswith(" ")
    has_trailing = raw_text.endswith(" ")
    core = raw_text.strip(" ")
    if not core:
        return ET.Element("mspace", width="1ex")
    mtext = ET.Element("mtext")
    mtext.text = core
    if not has_leading and not has_trailing:
        return mtext
    row = ET.Element("mrow")
    if has_leading:
        ET.SubElement(row, "mspace", width="1ex")
    row.append(mtext)
    if has_trailing:
        ET.SubElement(row, "mspace", width="1ex")
    return row


class MathMLTransformer(Transformer[Token, ET.Element]):
    """Transformation specification for AsciiMath AST to MathML ElementTree."""

    _UNDER_OPS: frozenset[str] = frozenset(
        {
            "∑",
            "∏",
            "∫",
            "∮",
            "∬",
            "∭",
            "⋂",
            "⋃",
            "⋀",
            "⋁",
            "lim",
            "min",
            "max",
            "inf",
            "lub",
            "glb",
        }
    )

    def __init__(self) -> None:
        super().__init__()
        # Hold strong refs alongside metadata so CPython never reuses `id()` mid-transform.
        self._removable_groups: dict[int, tuple[ET.Element, ET.Element]] = {}
        self._expr_items: dict[int, tuple[ET.Element, list[ET.Element]]] = {}
        self._comma_ids: dict[int, ET.Element] = {}
        self._row_groups: dict[int, tuple[ET.Element, str, list[ET.Element]]] = {}
        self._underover_elems: dict[int, ET.Element] = {}

    def _unwrap_group(self, elem: ET.Element) -> ET.Element:
        """Strip one layer of outer grouping `(...)` or `{...}` per AsciiMath spec."""
        entry = self._removable_groups.get(id(elem))
        return entry[1] if entry is not None else elem

    def _get_items(self, elem: ET.Element) -> list[ET.Element]:
        entry = self._expr_items.get(id(elem))
        return entry[1] if entry is not None else [elem]

    def _split_top_commas(self, items: list[ET.Element]) -> list[list[ET.Element]] | None:
        """Split direct `expr` items on top-level `,` tokens; return `None` if malformed."""
        segments: list[list[ET.Element]] = []
        curr: list[ET.Element] = []
        for item in items:
            if id(item) in self._comma_ids:
                if not curr:
                    return None
                segments.append(curr)
                curr = []
            else:
                curr.append(item)
        if not curr:
            return None
        segments.append(curr)
        return segments

    def expr(self, children: list[_Child]) -> ET.Element:
        """Combine horizontal terms and record top-level item lists for matrix detection."""
        elements = [c for c in children if isinstance(c, ET.Element)]
        if len(elements) == 1:
            return elements[0]
        row = ET.Element("mrow")
        row.extend(elements)
        self._expr_items[id(row)] = (row, elements)
        return row

    def term(self, children: list[_Child]) -> ET.Element:
        """Fold left-associative `/` `<mfrac>` chains when `DIV` is present."""
        operands = [c for c in children if isinstance(c, ET.Element)]
        if len(operands) == 1:
            return operands[0]
        acc = self._unwrap_group(operands[0])
        for rhs in operands[1:]:
            frac = ET.Element("mfrac")
            frac.append(acc)
            frac.append(self._unwrap_group(rhs))
            acc = frac
        return acc

    def neg_expr(self, children: list[_Child]) -> ET.Element:
        """Wrap unary minus in fraction denominators (`a / -b`)."""
        operand = next(c for c in children if isinstance(c, ET.Element))
        row = ET.Element("mrow")
        minus_el = ET.SubElement(row, "mo")
        minus_el.text = "-"
        row.append(operand)
        return row

    def _is_underover_base(self, base: ET.Element) -> bool:
        if id(base) in self._underover_elems:
            return True
        return base.tag == "mo" and bool(base.text and base.text in self._UNDER_OPS)

    def inter_expr(self, children: list[_Child]) -> ET.Element:
        """Attach optional subscript/superscript/prime tails to `simple_expr`."""
        base = children[0]
        assert isinstance(base, ET.Element)
        if len(children) == 1:
            return base
        spec = children[1]
        assert isinstance(spec, tuple)
        kind, args = spec
        is_uo = self._is_underover_base(base)
        if kind == "sub":
            tag = "munder" if is_uo else "msub"
        elif kind == "sup":
            tag = "mover" if is_uo else "msup"
        else:
            tag = "munderover" if is_uo else "msubsup"
        node = ET.Element(tag)
        node.append(base)
        for arg in args:
            node.append(arg)
        return node

    def script_sub(self, children: list[_Child]) -> _ScriptSpec:
        sub_el = next(c for c in children if isinstance(c, ET.Element))
        unwrapped_sub = self._unwrap_group(sub_el)
        if len(children) == 3 and isinstance(children[2], tuple):
            _, ext_args = children[2]
            return ("subsup", [unwrapped_sub, *ext_args])
        return ("sub", [unwrapped_sub])

    def script_sup(self, children: list[_Child]) -> _ScriptSpec:
        sup_el = next(c for c in children if isinstance(c, ET.Element))
        return ("sup", [self._unwrap_group(sup_el)])

    def ext_sup(self, children: list[_Child]) -> _ScriptSpec:
        sup_el = next(c for c in children if isinstance(c, ET.Element))
        return ("ext", [self._unwrap_group(sup_el)])

    def ext_prime(self, children: list[_Child]) -> _ScriptSpec:
        prime_tok = next(c for c in children if isinstance(c, Token))
        return ("ext", [_prime_mo(prime_tok)])

    # ── Grouping, Matrices & Symmetric Fences ────────────────────────────────

    def _assemble_mtable(
        self,
        row_cells_list: list[list[ET.Element]],
        left_display: str,
        right_display: str,
    ) -> ET.Element:
        wrapper = ET.Element("mrow")
        if left_display:
            left_mo = ET.SubElement(wrapper, "mo")
            left_mo.text = left_display
        mtable = ET.SubElement(wrapper, "mtable")
        for cells in row_cells_list:
            mtr = ET.SubElement(mtable, "mtr")
            for cell in cells:
                mtd = ET.SubElement(mtr, "mtd")
                mtd.append(cell)
        if right_display:
            right_mo = ET.SubElement(wrapper, "mo")
            right_mo.text = right_display
        return wrapper

    def _try_build_matrix(
        self,
        inner_expr: ET.Element,
        left_b: str,
        right_b: str,
        *,
        allowed_row_lefts: frozenset[str],
        allow_single_row_bmatrix: bool = False,
    ) -> ET.Element | None:
        segments = self._split_top_commas(self._get_items(inner_expr))
        if segments is None:
            return None

        if len(segments) >= 2:
            row_cells_list: list[list[ET.Element]] = []
            for seg in segments:
                if len(seg) != 1:
                    return None
                row_info = self._row_groups.get(id(seg[0]))
                if row_info is None or row_info[1] not in allowed_row_lefts:
                    return None
                row_cells_list.append(row_info[2])
            return self._assemble_mtable(
                row_cells_list,
                _LEFT_BRACKET_MAP.get(left_b, left_b),
                _RIGHT_BRACKET_MAP.get(right_b, right_b),
            )

        if allow_single_row_bmatrix and len(segments[0]) == 1:
            row_info = self._row_groups.get(id(segments[0][0]))
            if row_info is not None and row_info[1] == "[" and len(row_info[2]) >= 2:
                return self._assemble_mtable([row_info[2]], "[", "]")

        return None

    def grouped_item(self, children: list[_Child]) -> ET.Element:
        """Build grouped expressions, matrices (including piecewise), and `(x+y)'` primes."""
        left_tok = children[0]
        inner_expr = children[1]
        right_tok = children[2]
        assert isinstance(inner_expr, ET.Element)
        left_b = str(left_tok)
        right_b = str(right_tok)
        prime_tok = children[3] if len(children) == 4 and isinstance(children[3], Token) else None

        matrix_el = self._try_build_matrix(
            inner_expr,
            left_b,
            right_b,
            allowed_row_lefts=frozenset({"(", "[", "{"}),
            allow_single_row_bmatrix=(left_b == "[" and right_b == "]"),
        )
        if matrix_el is not None:
            result_el = matrix_el
        else:
            row = ET.Element("mrow")
            left_display = _LEFT_BRACKET_MAP.get(left_b, left_b)
            right_display = _RIGHT_BRACKET_MAP.get(right_b, right_b)
            if left_display:
                left_op = ET.SubElement(row, "mo")
                left_op.text = left_display
            row.append(inner_expr)
            if right_display:
                right_op = ET.SubElement(row, "mo")
                right_op.text = right_display

            if (left_b, right_b) in _SYMMETRIC_ROW_BRACKETS:
                self._removable_groups[id(row)] = (row, inner_expr)
                segments = self._split_top_commas(self._get_items(inner_expr))
                if segments is not None:
                    cells = [_pack_elements(seg) for seg in segments]
                    self._row_groups[id(row)] = (row, left_b, cells)
            elif left_b == "{:" and right_b == ":}":
                self._removable_groups[id(row)] = (row, inner_expr)

            result_el = row

        if prime_tok is not None:
            msup = ET.Element("msup")
            msup.append(result_el)
            msup.append(_prime_mo(prime_tok))
            return msup
        return result_el

    def abs_val(self, children: list[_Child]) -> ET.Element:
        """Map `|expr|` to `<mrow><mo>|</mo>...<mo>|</mo></mrow>` or `vmatrix`."""
        inner = next(c for c in children if isinstance(c, ET.Element))
        matrix_el = self._try_build_matrix(
            inner,
            "|",
            "|",
            allowed_row_lefts=frozenset({"(", "["}),
        )
        if matrix_el is not None:
            return matrix_el
        mrow = ET.Element("mrow")
        bar_l = ET.SubElement(mrow, "mo")
        bar_l.text = "|"
        mrow.append(inner)
        bar_r = ET.SubElement(mrow, "mo")
        bar_r.text = "|"
        return mrow

    def norm(self, children: list[_Child]) -> ET.Element:
        """Map `||expr||` to `<mrow><mo>∥</mo>...<mo>∥</mo></mrow>`."""
        inner = next(c for c in children if isinstance(c, ET.Element))
        mrow = ET.Element("mrow")
        norm_l = ET.SubElement(mrow, "mo")
        norm_l.text = "∥"
        mrow.append(inner)
        norm_r = ET.SubElement(mrow, "mo")
        norm_r.text = "∥"
        return mrow

    # ── Standard mathematical functions (`sin`, `log`, `gcd`, `det`, ...) ────

    def func_atom(self, children: list[_Child]) -> ET.Element:
        """Render standalone standard function names as upright `<mo>`."""
        el = ET.Element("mo")
        el.text = str(children[0])
        return el

    def func_sub_or_subsup(self, children: list[_Child]) -> _ScriptSpec:
        atoms = [self._unwrap_group(c) for c in children if isinstance(c, ET.Element)]
        tag = "msubsup" if len(atoms) == 2 else "msub"
        return (tag, atoms)

    def func_sup(self, children: list[_Child]) -> _ScriptSpec:
        atoms = [self._unwrap_group(c) for c in children if isinstance(c, ET.Element)]
        return ("msup", atoms)

    def func_expr(self, children: list[_Child]) -> ET.Element:
        """Render `sin(x)`, `sin^2(x)`, `log_2(x)`, `gcd(a, b)` preserving argument parens."""
        op_el = ET.Element("mo")
        op_el.text = str(children[0])

        arg_el = children[-1]
        assert isinstance(arg_el, ET.Element)

        if len(children) == 3 and isinstance(children[1], tuple):
            script_tag, script_args = children[1]
            script_el = ET.Element(script_tag)
            script_el.append(op_el)
            for s_arg in script_args:
                script_el.append(s_arg)
            head_el = script_el
        else:
            head_el = op_el

        row = ET.Element("mrow")
        row.append(head_el)
        row.append(arg_el)
        return row

    # ── Unary & Binary layout operations ─────────────────────────────────────

    def unary(self, children: list[_Child]) -> ET.Element:
        """Map unary layout operations, stripping outer grouping parens per AsciiMath spec."""
        op, raw_operand = children
        assert isinstance(raw_operand, ET.Element)
        operand = self._unwrap_group(raw_operand)
        op_str = str(op)

        if op_str == "sqrt":
            sqrt_node = ET.Element("msqrt")
            sqrt_node.append(operand)
            return sqrt_node
        if op_str == "text":
            if operand.tag in ("mtext", "mspace") or (
                operand.tag == "mrow" and any(child.tag in ("mtext", "mspace") for child in operand)
            ):
                return operand
            return _build_text_element("".join(operand.itertext()))
        if op_str in ("abs", "norm", "floor", "ceil"):
            fence_map = {
                "abs": ("|", "|"),
                "norm": ("∥", "∥"),
                "floor": ("⌊", "⌋"),
                "ceil": ("⌈", "⌉"),
            }
            l_glyph, r_glyph = fence_map[op_str]
            mrow = ET.Element("mrow")
            l_mo = ET.SubElement(mrow, "mo")
            l_mo.text = l_glyph
            mrow.append(operand)
            r_mo = ET.SubElement(mrow, "mo")
            r_mo.text = r_glyph
            return mrow
        if op_str in _ACCENT_MAP:
            mover = ET.Element("mover")
            mover.append(operand)
            accent = ET.SubElement(mover, "mo")
            accent.text = _ACCENT_MAP[op_str]
            return mover
        if op_str in ("ul", "ubrace", "underbrace"):
            munder = ET.Element("munder")
            munder.append(operand)
            under_mo = ET.SubElement(munder, "mo")
            under_mo.text = "̱" if op_str == "ul" else "⏟"
            if op_str in ("ubrace", "underbrace"):
                self._underover_elems[id(munder)] = munder
            return munder
        if op_str in ("obrace", "overbrace", "overarc", "overparen"):
            mover = ET.Element("mover")
            mover.append(operand)
            over_mo = ET.SubElement(mover, "mo")
            over_mo.text = "⏞" if op_str in ("obrace", "overbrace") else "⌒"
            if op_str in ("obrace", "overbrace"):
                self._underover_elems[id(mover)] = mover
            return mover
        if op_str == "cancel":
            menclose = ET.Element("menclose", notation="updiagonalstrike")
            menclose.append(operand)
            return menclose
        mstyle = ET.Element("mstyle", mathvariant=_STYLE_MAP[op_str])
        mstyle.append(operand)
        return mstyle

    def _extract_color(self, node: ET.Element) -> str:
        """Extract color value string from unwrapped operand node."""
        if node.tag in ("mi", "mtext") and node.text:
            return str(node.text).strip("\"' ")
        return "".join(elem.text for elem in node.iter() if elem.text).strip("\"' ")

    def binary(self, children: list[_Child]) -> ET.Element:
        """Handle binary layout operations (`frac`, `root`, `stackrel`, `overset`, `underset`, `color`)."""
        op_token, raw_left, raw_right = children
        assert isinstance(raw_left, ET.Element)
        assert isinstance(raw_right, ET.Element)
        left = self._unwrap_group(raw_left)
        right = self._unwrap_group(raw_right)
        op = str(op_token)

        if op == "frac":
            frac = ET.Element("mfrac")
            frac.append(left)
            frac.append(right)
            return frac
        if op == "root":
            # AsciiMath `root(index)(radicand)` -> MathML `<mroot> radicand index </mroot>`
            root = ET.Element("mroot")
            root.append(right)
            root.append(left)
            return root
        if op in ("stackrel", "overset"):
            mover = ET.Element("mover")
            mover.append(right)
            mover.append(left)
            return mover
        if op == "underset":
            munder = ET.Element("munder")
            munder.append(right)
            munder.append(left)
            return munder
        color_val = self._extract_color(left)
        mstyle = ET.Element("mstyle", mathcolor=color_val)
        mstyle.append(right)
        return mstyle

    def ident_prime(self, children: list[_Child]) -> ET.Element:
        """Transform `f'`, `f''`, `alpha'` into `<msup><mi>...</mi><mo>′</mo></msup>`."""
        base_str = str(children[0])
        msup = ET.Element("msup")
        base_el = ET.Element("mi")
        base_el.text = _SPECIAL_IDENT_MAP.get(base_str, base_str)
        msup.append(base_el)
        msup.append(_prime_mo(str(children[1])))
        return msup

    def atom(self, children: list[_Child]) -> ET.Element:
        """Map terminal tokens (`IDENTIFIER`, `NUMBER`, `OPERATOR`, `TEXT`) to MathML."""
        token = children[0]
        assert isinstance(token, Token)

        if token.type == "NUMBER":
            el = ET.Element("mn")
            el.text = str(token)
        elif token.type in ("OPERATOR", "SYMBOL_CONST", "MINUS"):
            op_text = str(token)
            if op_text in _SPACE_MAP:
                return ET.Element("mspace", width=_SPACE_MAP[op_text])
            el = ET.Element("mo")
            el.text = _SYMBOL_MAP.get(op_text, op_text)
            if op_text == ",":
                self._comma_ids[id(el)] = el
        elif token.type == "EMPTYSET_SLASH":
            el = ET.Element("mo")
            el.text = "∅"
        elif token.type == "SET_DIFF":
            el = ET.Element("mo")
            el.text = "∖"
        elif token.type == "TEXT":
            el = _build_text_element(_TEXT_ESCAPE_RE.sub(r"\1", str(token)[1:-1]))
        else:
            token_str = str(token)
            if token_str in _LARGE_OP_IDENT_MAP:
                el = ET.Element("mo")
                el.text = _LARGE_OP_IDENT_MAP[token_str]
            else:
                el = ET.Element("mi")
                el.text = _SPECIAL_IDENT_MAP.get(token_str, token_str)
        return el
