"""Synchronization tests between grammar.lark, transformer lookup tables, and public API."""

from __future__ import annotations

import ast
import re
import xml.etree.ElementTree as ET
from importlib.resources import files
from pathlib import Path
from types import MappingProxyType

import asciimath2mathml
from asciimath2mathml import MATHML_NS, CacheInfo, convert
from asciimath2mathml.transformer import (
    _ACCENT_MAP,
    _LARGE_OP_IDENT_MAP,
    _LEFT_BRACKET_MAP,
    _PRIME_MAP,
    _RIGHT_BRACKET_MAP,
    _SPACE_MAP,
    _SPECIAL_IDENT_MAP,
    _STYLE_MAP,
    _SYMBOL_MAP,
)


def _load_grammar() -> str:
    raw = files("asciimath2mathml").joinpath("grammar.lark").read_text(encoding="utf-8")
    return re.sub(r"^\s*//.*$", "", raw, flags=re.MULTILINE)


def _extract_rule_block(grammar: str, rule_name: str) -> str:
    match = re.search(
        rf"^{rule_name}(?:\.\d+)?:\s*(.+?)(?=\n[A-Za-z_][A-Za-z0-9_.]*:|\n%|\Z)",
        grammar,
        re.MULTILINE | re.DOTALL,
    )
    assert match is not None, f"Rule {rule_name!r} not found in grammar.lark"
    return match.group(1)


def _extract_quoted_literals(block: str) -> set[str]:
    return set(re.findall(r'"([^"]+)"', block))


def _is_ident_like_operator(token: str) -> bool:
    return len(token) >= 2 and token[0].isascii() and token[0].isalpha()


def _extract_identifier_lookahead(grammar: str) -> tuple[str, set[str]]:
    ident_block = _extract_rule_block(grammar, "IDENTIFIER")
    first_regex = re.search(r"/([^/]+)/", ident_block)
    assert first_regex is not None, "Primary IDENTIFIER regex not found in grammar.lark"
    ident_pattern = first_regex.group(1)

    lookahead_match = re.match(
        r"^\(\?!\(\?:(.+)\)\)\[A-Za-z\]\[A-Za-z0-9\]\*$",
        ident_pattern,
    )
    assert lookahead_match is not None, f"Unexpected IDENTIFIER regex shape: {ident_pattern!r}"

    raw_body = lookahead_match.group(1)
    # Flatten nested `(?:...)` boundary group and unescape regex-escaped literals (`o\+`, `o\.`).
    flattened = re.sub(r"\(\?:([^)]+)\)(?:\\b|\(\?!\[A-Za-z0-9\]\))", r"\1", raw_body)
    unescaped = re.sub(r"\\([+.])", r"\1", flattened)
    entries = {part for part in unescaped.split("|") if part}
    return ident_pattern, entries


def _extract_rule_tokens(grammar: str, rule_name: str) -> set[str]:
    block = _extract_rule_block(grammar, rule_name)
    tokens = set(_extract_quoted_literals(block))
    for regex_match in re.finditer(r"/\(\?:([^)]+)\)", block):
        tokens.update(part for part in regex_match.group(1).split("|") if part)
    return tokens


def test_grammar_and_transformer_operators_in_identifier_lookahead() -> None:
    """Every multi-char identifier-like operator/symbol must be excluded by IDENTIFIER."""
    grammar = _load_grammar()
    ident_pattern, lookahead_entries = _extract_identifier_lookahead(grammar)

    unary_ops = _extract_rule_tokens(grammar, "UNARY_OP")
    binary_ops = _extract_rule_tokens(grammar, "BINARY_OP")
    func_ops = _extract_rule_tokens(grammar, "FUNC_OP")
    symbol_consts = _extract_rule_tokens(grammar, "SYMBOL_CONST")
    operators = _extract_quoted_literals(_extract_rule_block(grammar, "OPERATOR"))

    grammar_ident_like = {
        tok
        for tok in (unary_ops | binary_ops | func_ops | symbol_consts | operators)
        if _is_ident_like_operator(tok)
    }
    transformer_ident_like = {
        key
        for mapping in (_SYMBOL_MAP, _ACCENT_MAP, _STYLE_MAP, _SPACE_MAP)
        for key in mapping
        if _is_ident_like_operator(key)
    }

    # Every transformer lookup key must correspond to a grammar token.
    assert transformer_ident_like <= (unary_ops | symbol_consts | operators)

    expected_lookahead = grammar_ident_like | transformer_ident_like
    assert lookahead_entries == expected_lookahead, (
        "IDENTIFIER negative lookahead drifted from grammar/transformer operators: "
        f"missing={sorted(expected_lookahead - lookahead_entries)}, "
        f"extra={sorted(lookahead_entries - expected_lookahead)}"
    )

    for sym in sorted(grammar_ident_like | transformer_ident_like):
        assert re.match(ident_pattern, sym) is None, (
            f"IDENTIFIER regex unexpectedly matched operator {sym!r}"
        )
        if sym.isalnum():
            assert re.fullmatch(ident_pattern, f"{sym}x") is not None, (
                f"IDENTIFIER lookahead blocked longer identifier {sym + 'x'!r}"
            )

    # Single-letter 'o' must remain a valid identifier despite 'o+' / 'o.' exclusions.
    assert re.fullmatch(ident_pattern, "o") is not None


def test_hoisted_lookup_maps_are_immutable_mapping_proxies() -> None:
    """Module-level lookup tables must be immutable MappingProxyType instances."""
    for mapping in (
        _SYMBOL_MAP,
        _ACCENT_MAP,
        _STYLE_MAP,
        _PRIME_MAP,
        _SPACE_MAP,
        _LARGE_OP_IDENT_MAP,
        _SPECIAL_IDENT_MAP,
        _LEFT_BRACKET_MAP,
        _RIGHT_BRACKET_MAP,
    ):
        assert isinstance(mapping, MappingProxyType)


def test_pruned_dead_and_duplicate_entries() -> None:
    """Dead '\\\\\\\\' symbol-map entry and duplicate 'oo' IDENTIFIER literal stay pruned."""
    grammar = _load_grammar()
    ident_literals = _extract_quoted_literals(_extract_rule_block(grammar, "IDENTIFIER"))
    assert "oo" not in ident_literals
    assert "\\\\" not in _SYMBOL_MAP

    oo_elem = ET.fromstring(convert("oo"))
    assert oo_elem[0].tag.endswith("mo")
    assert oo_elem[0].text == "∞"

    oox_elem = ET.fromstring(convert("oox"))
    assert oox_elem[0].tag.endswith("mi")
    assert oox_elem[0].text == "oox"

    diff_elem = ET.fromstring(convert(r"A \\ B"))
    assert diff_elem[0][1].tag.endswith("mo")
    assert diff_elem[0][1].text == "∖"


def test_public_exports_all_and_zero_type_ignores() -> None:
    """Public modules declare __all__, ConvertCallable is removed, and src/ has zero type: ignore."""
    assert "CacheInfo" in asciimath2mathml.__all__
    assert "MATHML_NS" in asciimath2mathml.__all__
    assert "ConvertCallable" not in asciimath2mathml.__all__
    assert asciimath2mathml.CacheInfo is CacheInfo
    assert asciimath2mathml.MATHML_NS == MATHML_NS

    pkg_dir = Path(asciimath2mathml.__file__).parent
    missing_all: list[str] = []
    type_ignores: list[str] = []
    for py_file in sorted(pkg_dir.glob("*.py")):
        src = py_file.read_text(encoding="utf-8")
        if re.search(r"#\s*type:\s*ignore", src):
            type_ignores.append(py_file.name)
        if py_file.name == "__main__.py":
            continue
        tree = ast.parse(src)
        has_all = any(
            isinstance(node, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == "__all__" for t in node.targets)
            for node in tree.body
        )
        if not has_all:
            missing_all.append(py_file.name)

    assert not missing_all, f"Public modules missing __all__: {missing_all}"
    assert not type_ignores, f"Unexpected '# type: ignore' comments in: {type_ignores}"

    cli_src = (pkg_dir / "cli.py").read_text(encoding="utf-8")
    assert "convert_to_element" not in cli_src
    assert "ElementTree" not in cli_src


def test_syntax_reference_doc_covers_all_grammar_and_symbol_tokens() -> None:
    """docs/syntax-reference.adoc must document every supported token and symbol."""
    from pathlib import Path

    doc_path = Path(__file__).resolve().parents[1] / "docs" / "syntax-reference.adoc"
    assert doc_path.is_file(), f"Missing syntax reference doc: {doc_path}"
    raw_doc = doc_path.read_text(encoding="utf-8")
    normalized_doc = raw_doc.replace(r"\|", "|")

    grammar = _load_grammar()
    expected_tokens = (
        _extract_rule_tokens(grammar, "UNARY_OP")
        | _extract_rule_tokens(grammar, "BINARY_OP")
        | _extract_rule_tokens(grammar, "FUNC_OP")
        | _extract_rule_tokens(grammar, "SYMBOL_CONST")
        | _extract_quoted_literals(_extract_rule_block(grammar, "OPERATOR"))
        | _extract_quoted_literals(_extract_rule_block(grammar, "LEFT_BRACKET"))
        | _extract_quoted_literals(_extract_rule_block(grammar, "RIGHT_BRACKET"))
        | set(_SYMBOL_MAP)
        | set(_ACCENT_MAP)
        | set(_STYLE_MAP)
        | set(_SPACE_MAP)
        | set(_LARGE_OP_IDENT_MAP)
        | set(_SPECIAL_IDENT_MAP)
        | {"O/", r"\\", "||", "|", "/", "_", "^", "'", "''", "'''"}
    )

    missing = [tok for tok in sorted(expected_tokens) if tok not in normalized_doc]
    assert not missing, f"Tokens missing from docs/syntax-reference.adoc: {missing}"
