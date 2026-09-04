# asciimath2mathml Roadmap

This document outlines the prioritized implementation plan to achieve full coverage of the official [AsciiMath specification](https://asciimath.org/), expanding beyond the initial `latex2mathml` feature baseline.

For the exhaustive item-by-item symbol inventory with target MathML elements, refer to [`uncovered_symbols_mapping.md`](./uncovered_symbols_mapping.md) and [`COVERAGE_CHECKLIST.md`](./COVERAGE_CHECKLIST.md).

---

## Priorities & Architecture Strategy

Implementation is broken down into four tiers, ordered from lowest architectural risk and highest utility to higher-order syntax extensions:

```mermaid
flowchart TD
    T1["Tier 1: Token & Symbol Map Additions<br/>(Zero architectural risk, pure lexer/dict lookup)"]
    T2["Tier 2: Arrow Variants & Semidirect Products<br/>(Explicit token priorities, delimiter conflict resolution)"]
    T3["Tier 3: Functional Forms & Big Operators<br/>(Unary op integration, big operators with limits)"]
    T4["Tier 4: Higher-Order Structural Constructs<br/>(Multi-arg commands, stacking, cancel, color)"]

    T1 --> T2 --> T3 --> T4
```

---

## Tier 1: Token & Symbol Map Additions
*Goal: Broaden everyday mathematical notation with zero risk of grammar ambiguities or Earley chart explosions.*

### 1.1 Relational & Binary Operators
- Fix `!=` to emit `<mo>≠</mo>` instead of literal `!=`.
- Approximation & order: `~=` (`≅`), `-<` (`≺`), `>-` (`≻`), `-<=` (`⪯`), `>-=` (`⪰`).
- Double inequalities: `mlt` (`≪`), `mgt` (`≫`).
- Circled operators: `o+` (`⊕`), `ox` (`⊗`), `o.` (`⊙`), `@` (`∘`).
- Lattice / logic: `^^` (`∧`), `vv` (`∨`), `_|_` (`⊥`), `TT` (`⊤`).
- Multiplication / star variants: `**` (`∗`), `***` (`⋆`).

### 1.2 Blackboard Bold Sets & Mathematical Constants
- Number sets: `CC` (`ℂ`), `NN` (`ℕ`), `QQ` (`ℚ`), `RR` (`ℝ`), `ZZ` (`ℤ`).
- Ellipses: `cdots` (`⋯`), `vdots` (`⋮`), `ddots` (`⋱`).
- Constants & geometric shapes: `aleph` (`ℵ`), `diamond` (`◇`), `square` (`□`), `O/` (`∅`).

### 1.3 Greek Letter Variants
- Greek symbol variants: `varepsilon` (`ɛ`), `vartheta` (`ϑ`), `varphi` (`ϕ`).

### 1.4 Standard TeX Command Aliases
Map standard TeX names (without backslashes) to their AsciiMath operator equivalents:
- `times` (`×`), `div` (`÷`), `pm` (`±`), `ne` (`≠`), `le` (`≤`), `ge` (`≥`), `lt` (`<`), `gt` (`>`)
- `infty` (`∞`), `partial` (`∂`), `nabla` (`∇`)
- `forall` (`∀`), `exists` (`∃`), `neg` (`¬`), `implies` (`⇒`), `iff` (`⇔`), `therefore` (`∴`), `because` (`∵`)
- `subset` (`⊂`), `supset` (`⊃`), `subseteq` (`⊆`), `supseteq` (`⊇`)

---

## Tier 2: Arrow Variants & Semidirect Products
*Goal: Support extended arrows and composite relation symbols requiring explicit terminal ordering and priorities (`.2`).*

### 2.1 Extended Arrow Syntax
- Lowercase arrow aliases: `rarr` (`→`), `larr` (`←`), `harr` (`↔`).
- Tail & double-headed arrows: `>->` (`↣`, `rightarrowtail`), `->>` (`↠`, `twoheadrightarrow`), `>->>` (`⤖`, `twoheadrightarrowtail`).

### 2.2 Turnstiles & Semidirect Products
- Logic turnstiles: `|--` (`⊢`, `vdash`), `|==` (`⊨`, `models`).
- Semidirect & bowtie: `|><` (`⋉`, `ltimes`), `><|` (`⋊`, `rtimes`), `|><|` (`⋈`, `bowtie`).
- Geometry symbols: `/_` (`∠`, `angle`), `/_\\` (`△`, `triangle`), `frown` (`⌢`).

---

## Tier 3: Functional Forms & N-ary Big Operators
*Goal: Integrate functional bracket wrappers and large operators with limit placement.*

### 3.1 Functional Brackets & Blackboard Bold Function
- `floor(...)` $\to$ `<mrow><mo>⌊</mo>...<mo>⌋</mo></mrow>`
- `ceil(...)` $\to$ `<mrow><mo>⌈</mo>...<mo>⌉</mo></mrow>`
- `bbb(...)` $\to$ `<mstyle mathvariant="double-struck">...`

### 3.2 N-ary Big Operators with Sub/Sup Limits
- Big operators: `nnn` / `bigcap` (`⋂`), `uuu` / `bigcup` (`⋃`), `^^^` / `bigwedge` (`⋀`), `vvv` / `bigvee` (`⋁`).
- Connect into `sub` and `sub_sup` transformation to render limits under/over via `<munderover>` and `<munder>`.

---

## Tier 4: Higher-Order Structural Constructs
*Goal: Introduce multi-argument functional grammar rules for accents, enclosures, and styling.*

### 4.1 Stacking & Annotations
- `overset(top)(base)` $\to$ `<mover><base><top></mover>`
- `underset(bottom)(base)` $\to$ `<munder><base><bottom></munder>`

### 4.2 Horizontal Braces & Arcs
- Underbrace: `ubrace(expr)` / `underbrace(expr)` $\to$ `<munder><expr><mo>⏟</mo></munder>`
- Overbrace: `obrace(expr)` / `overbrace(expr)` $\to$ `<mover><expr><mo>⏞</mo></mover>`
- Overarc: `overarc(expr)` $\to$ `<mover><expr><mo>⌒</mo></mover>`

### 4.3 Cancellations & Color
- Strike-through: `cancel(expr)` $\to$ `<menclose notation="updiagonalstrike"><expr></menclose>`
- Color styling: `color(name)(expr)` $\to$ `<mstyle mathcolor="name"><expr></mstyle>`
