# AsciiMath Coverage Checklist - Matching latex2mathml Breadth

This document maps latex2mathml features to their AsciiMath equivalents to guide implementation.

## Status Legend
- ✅ Implemented and tested
- 🔄 In progress
- ❌ Not yet implemented

## Core Features

### Basic Elements
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Identifiers | `x`, `xyz` | `x`, `xyz` | ✅ |
| Numbers | `3`, `12.34` | `3`, `12.34` | ✅ |
| Operators | `+`, `-`, `*` | `+`, `-`, `*` | ✅ |
| Groups | `{a}` | `(a)` or just `a` | ✅ |

### Scripts
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Subscript | `a_b` | `a_b` | ✅ |
| Superscript | `a^b` | `a^b` | ✅ |
| Combined | `a_b^c` | `a_b^c` | ✅ |

### Fractions and Roots
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Fraction | `\frac{1}{2}` | `1/2` or `frac{1}{2}` | ✅ |
| Square root | `\sqrt{2}` | `sqrt(2)` | ✅ |
| Nth root | `\sqrt[3]{2}` | `root(3)(2)` | ✅ |

### Large Operators
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Sum | `\sum` | `sum` | ✅ |
| Product | `\prod` | `prod` | ✅ |
| Integral | `\int` | `int` | ✅ |
| Contour integral | `\oint` | `oint` | ✅ |
| Limit | `\lim` | `lim` | ✅ |
| Double integral | `\iint` | `iint` | ✅ |
| Triple integral | `\iiint` | `iiint` | ✅ |
| Big intersection | `\bigcap` | `nnn` or `bigcap` | ✅ |
| Big union | `\bigcup` | `uuu` or `bigcup` | ✅ |
| Big wedge | `\bigwedge` | `^^^` or `bigwedge` | ✅ |
| Big vee | `\bigvee` | `vvv` or `bigvee` | ✅ |

### Trigonometric Functions
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Sine | `\sin` | `sin` | ✅ |
| Cosine | `\cos` | `cos` | ✅ |
| Tangent | `\tan` | `tan` | ✅ |
| Cotangent | `\cot` | `cot` | ✅ |
| Secant | `\sec` | `sec` | ✅ |
| Cosecant | `\csc` | `csc` | ✅ |
| Arcsine | `\arcsin` | `arcsin` | ✅ |
| Arccosine | `\arccos` | `arccos` | ✅ |
| Arctangent | `\arctan` | `arctan` | ✅ |

### Hyperbolic Functions
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| sinh | `\sinh` | `sinh` | ✅ |
| cosh | `\cosh` | `cosh` | ✅ |
| tanh | `\tanh` | `tanh` | ✅ |
| coth | `\coth` | `coth` | ✅ |

### Logarithms
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Natural log | `\ln` | `ln` | ✅ |
| Log | `\log` | `log` | ✅ |
| Log with base | `\log_2` | `log_2` | ✅ |
| Exponential | `\exp` | `exp` | ✅ |

### Matrices
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Basic matrix | `\begin{matrix}...\end{matrix}` | `[[a,b],[c,d]]` | ✅ |
| Parentheses matrix | `\begin{pmatrix}...\end{pmatrix}` | `((a,b),(c,d))` | ✅ |
| Brackets matrix | `\begin{bmatrix}...\end{bmatrix}` | `[[a,b],[c,d]]` (already brackets) | ✅ |
| Braces matrix | `\begin{Bmatrix}...\end{Bmatrix}` | `{{a,b},{c,d}}` | ✅ |
| Determinant | `\begin{vmatrix}...\end{vmatrix}` | `|(a,b),(c,d)|` or `|[a,b],[c,d]|` | ✅ |

### Greek Letters (lowercase)
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| alpha | `\alpha` | `alpha` | ✅ (identifier) |
| beta | `\beta` | `beta` | ✅ (identifier) |
| gamma | `\gamma` | `gamma` | ✅ (identifier) |
| delta | `\delta` | `delta` | ✅ (identifier) |
| epsilon | `\epsilon` | `epsilon` | ✅ (identifier) |
| pi | `\pi` | `pi` | ✅ (identifier) |
| omega | `\omega` | `omega` | ✅ (identifier) |
| (all lowercase) | various | various | ✅ (in grammar) |

### Greek Letters (uppercase)
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Gamma | `\Gamma` | `Gamma` | ✅ (identifier) |
| Delta | `\Delta` | `Delta` | ✅ (identifier) |
| Theta | `\Theta` | `Theta` | ✅ (identifier) |
| Lambda | `\Lambda` | `Lambda` | ✅ (identifier) |
| Pi | `\Pi` | `Pi` | ✅ (identifier) |
| Sigma | `\Sigma` | `Sigma` | ✅ (identifier) |
| Omega | `\Omega` | `Omega` | ✅ (identifier) |
| (all uppercase) | various | various | ✅ (in grammar) |

### Greek Letter Variants
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| varepsilon | `\varepsilon` | `varepsilon` | ✅ |
| vartheta | `\vartheta` | `vartheta` | ✅ |
| varphi | `\varphi` | `varphi` | ✅ |

### Special Symbols
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Infinity | `\infty` | `oo` or `infty` | ✅ |
| Partial | `\partial` | `del` or `partial` | ✅ |
| Nabla | `\nabla` | `grad` or `nabla` | ✅ |
| Plus-minus | `\pm` | `+-` or `pm` | ✅ |
| Minus-plus | `\mp` | `-+` | ✅ |
| Times | `\times` | `xx` or `times` | ✅ |
| Divide | `\div` | `-:` or `div` | ✅ |
| Centered dot | `\cdot` | `cdot` | ✅ |
| Not equal | `\neq` or `\ne` | `!=` or `ne` | ✅ |
| Less than equal | `\leq` or `\le` | `<=` or `le` | ✅ |
| Greater than equal | `\geq` or `\ge` | `>=` or `ge` | ✅ |
| Less than | `<` | `<` or `lt` | ✅ |
| Greater than | `>` | `>` or `gt` | ✅ |
| Much less | `\ll` | `<<` or `mlt` | ✅ |
| Much greater | `\gg` | `>>` or `mgt` | ✅ |
| Approximately | `\approx` | `~~` | ✅ |
| Congruent / Approx eq | `\cong` | `~=` | ✅ |
| Precedes | `\prec` | `-<` | ✅ |
| Succeeds | `\succ` | `>-` | ✅ |
| Precedes or equal | `\preceq` | `-<=` | ✅ |
| Succeeds or equal | `\succeq` | `>-=` | ✅ |
| Circled plus | `\oplus` | `o+` | ✅ |
| Circled times | `\otimes` | `ox` | ✅ |
| Circled dot | `\odot` | `o.` | ✅ |
| Composition | `\circ` | `@` | ✅ |
| Asterisk operator | `\ast` | `**` | ✅ |
| Star operator | `\star` | `***` | ✅ |
| Equivalent | `\equiv` | `-=` | ✅ |
| Proportional | `\propto` | `prop` | ✅ |
| Prime | `'` | `f'` (′, ″, ‴) | ✅ |
| Left semidirect | `\ltimes` | `\|><` | ✅ |
| Right semidirect | `\rtimes` | `><\|` | ✅ |
| Bowtie | `\bowtie` | `\|><\|` | ✅ |

### Ellipses
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Centered dots | `\cdots` | `cdots` | ✅ |
| Vertical dots | `\vdots` | `vdots` | ✅ |
| Diagonal dots | `\ddots` | `ddots` | ✅ |

### Constants and Geometric Shapes
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Aleph | `\aleph` | `aleph` | ✅ |
| Diamond | `\diamond` | `diamond` | ✅ |
| Square | `\square` | `square` | ✅ |
| Empty set (slash) | `\emptyset` | `O/` | ✅ |
| Angle | `\angle` | `/_` | ✅ |
| Triangle | `\triangle` | `/_\\` | ✅ |
| Frown | `\frown` | `frown` | ✅ |

### Arrows
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Right arrow | `\rightarrow` or `\to` | `->` or `rarr` | ✅ |
| Left arrow | `\leftarrow` or `\gets` | `<-` or `larr` | ✅ |
| Left-right arrow | `\leftrightarrow` | `<->` or `harr` | ✅ |
| Tail right arrow | `\rightarrowtail` | `>->` | ✅ |
| Two-headed right arrow | `\twoheadrightarrow` | `->>` | ✅ |
| Two-headed right arrow with tail | `\twoheadrightarrowtail` | `>->>` | ✅ |
| Double right (implies) | `\Rightarrow` or `\implies` | `=>` or `rArr` or `Rightarrow` or `implies` | ✅ |
| Double left | `\Leftarrow` | `lArr` or `Leftarrow` | ✅ |
| Double left-right | `\Leftrightarrow` or `\iff` | `<=>` or `hArr` or `Leftrightarrow` or `iff` | ✅ |
| Double up | `\Uparrow` | `uArr` or `Uparrow` | ✅ |
| Double down | `\Downarrow` | `dArr` or `Downarrow` | ✅ |
| Up arrow | `\uparrow` | `uarr` | ✅ |
| Down arrow | `\downarrow` | `darr` | ✅ |
| Maps to | `\mapsto` | `|->` | ✅ |

### Set Theory
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Empty set | `\emptyset` or `\varnothing` | `emptyset` or `O/` | ✅ |
| Element of | `\in` | `in` | ✅ |
| Not element of | `\notin` | `!in` or `notin` | ✅ |
| Contains | `\ni` | `ni` | ✅ |
| Subset | `\subset` | `sub` or `subset` | ✅ |
| Superset | `\supset` | `sup` or `supset` | ✅ |
| Subset or equal | `\subseteq` | `sube` or `subseteq` | ✅ |
| Superset or equal | `\supseteq` | `supe` or `supseteq` | ✅ |
| Intersection | `\cap` | `nn` or `cap` | ✅ |
| Union | `\cup` | `uu` or `cup` | ✅ |
| Set difference | `\setminus` | `\\` | ✅ |

### Number Sets (Blackboard Bold)
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Complex numbers | `\mathbb{C}` | `CC` | ✅ |
| Natural numbers | `\mathbb{N}` | `NN` | ✅ |
| Rational numbers | `\mathbb{Q}` | `QQ` | ✅ |
| Real numbers | `\mathbb{R}` | `RR` | ✅ |
| Integers | `\mathbb{Z}` | `ZZ` | ✅ |


### Logic
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| And | `\land` or `\wedge` | `and` or `^^` | ✅ |
| Or | `\lor` or `\vee` | `or` or `vv` | ✅ |
| Not | `\neg` or `\lnot` | `not` or `neg` | ✅ |
| For all | `\forall` | `AA` or `forall` | ✅ |
| Exists | `\exists` | `EE` or `exists` | ✅ |
| Does not exist | `\nexists` | `!EE` | ✅ |
| Top / True | `\top` | `TT` | ✅ |
| Bottom / False | `\bot` | `_|_` | ✅ |
| Therefore | `\therefore` | `:.` or `therefore` | ✅ |
| Because | `\because` | `:'` or `because` | ✅ |
| Proves / turnstile | `\vdash` | `\|--` | ✅ |
| Models / double turnstile | `\vDash` | `\|==` | ✅ |

### Accents and Decorations
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Hat | `\hat{a}` | `hat a` | ✅ |
| Bar | `\bar{a}` | `bar a` | ✅ |
| Tilde | `\tilde{a}` | `tilde a` | ✅ |
| Dot | `\dot{a}` | `dot a` | ✅ |
| Double dot | `\ddot{a}` | `ddot a` | ✅ |
| Vector arrow | `\vec{a}` | `vec a` | ✅ |
| Underline | `\underline{a}` | `ul a` | ✅ |
| Overline | `\overline{a}` | `bar a` | ✅ |

### Text Styles
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Text mode | `\text{...}` | `text(...)` | ✅ |
| Bold | `\mathbf{...}` | `bb(...)` | ✅ |
| Italic | `\mathit{...}` | (default for identifiers) | ✅ |
| Roman | `\mathrm{...}` | `rm(...)` | ✅ |
| Calligraphic | `\mathcal{...}` | `cc(...)` | ✅ |
| Fraktur | `\mathfrak{...}` | `fr(...)` | ✅ |
| Typewriter | `\mathtt{...}` | `tt(...)` | ✅ |
| Sans-serif | `\mathsf{...}` | `sf(...)` | ✅ |
| Blackboard bold | `\mathbb{...}` | `bbb(...)` (double-struck) or `bb(...)` | ✅ |

### Brackets and Delimiters
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Parentheses | `(...)` | `(...)` | ✅ |
| Brackets | `[...]` | `[...]` | ✅ |
| Braces | `\{...\}` | `{...}` | ✅ |
| Angle brackets | `\langle...\rangle` | `(:...:)` | ✅ |
| Floor | `\lfloor...\rfloor` | `\|__...__\|` or `floor(...)` | ✅ |
| Ceiling | `\lceil...\rceil` | `\|~...~\|` or `ceil(...)` | ✅ |
| Absolute value | `\|...\|` | `\|...\|` or `abs(...)` | ✅ |
| Norm | `\|\|...\|\|` | `\|\|...\|\|` or `norm(...)` | ✅ |

### Spacing
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Thin space | `\,` | Use actual space | ✅ (automatic) |
| Medium space | `\:` | Use actual space | ✅ (automatic) |
| Thick space | `\;` | Use actual space | ✅ (automatic) |
| Quad | `\quad` | Use actual space | ✅ (automatic) |

### Higher-Order Structural Constructs
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Overset | `\overset{top}{base}` | `overset(top)(base)` | ✅ |
| Underset | `\underset{bottom}{base}` | `underset(bottom)(base)` | ✅ |
| Underbrace | `\underbrace{...}` | `ubrace(...)` or `underbrace(...)` | ✅ |
| Overbrace | `\overbrace{...}` | `obrace(...)` or `overbrace(...)` | ✅ |
| Overarc | `\overarc{...}` | `overarc(...)` | ✅ |
| Strikeout / cancel | `\cancel{...}` | `cancel(...)` | ✅ |
| Font color | `\textcolor{color}{...}` | `color(color)(...)` | ✅ |

## Priority Implementation Order

### High Priority (Common Usage)
1. ✅ Trigonometric functions (sin, cos, tan, cot, sec, csc, arcsin, arccos, arctan)
2. ✅ Hyperbolic functions (sinh, cosh, tanh, coth)
3. ✅ Special symbols (infinity `oo`, times `xx`, divide `-:`, approx `~~`, equiv `-=`)
4. ✅ Arrows (left arrow, bidirectional arrows, maps-to)
5. ✅ Partial (`del`), Nabla (`grad`)
6. ✅ Accents (hat, bar, vec, dot, ddot, ul)

### Medium Priority (Mathematical Writing)
7. ✅ Set theory symbols (in, subset, union, intersection, empty set)
8. ✅ Logic symbols (does not exist `!EE`)
9. ✅ Prime notation for derivatives (f', f'', f''')
10. ✅ Comparison operators (much less `<<`, much greater `>>`)

### Lower Priority (Advanced/Specialized)
11. ✅ Matrix variants (pmatrix `((…))`, Bmatrix `{{…}}`, vmatrix `|rows|`)
12. ✅ Floor/ceiling brackets (`|__…__|`, `|~…~|`)
13. ✅ Angle bracket delimiters `(:...:)`, invisible fences `{:...:}`
14. ✅ Additional text styles (sans-serif `sf`, roman `rm`)
15. ✅ Up/down arrows (`uarr`, `darr`)
16. ✅ Set difference (`\\`)
17. ✅ Norm (`||...||` and `norm(...)`)
18. ✅ Centered dot (`cdot`)
19. ✅ Double-arrow aliases (`lArr`/`Leftarrow`, `rArr`/`Rightarrow`, `uArr`/`Uparrow`, `dArr`/`Downarrow`, `hArr`/`Leftrightarrow`)
20. ✅ Multiple integrals (`iint` ∬, `iiint` ∭) with sub/sup limits
21. ✅ Relational & binary operators (Tier 1.1: != ≠, ~= ≅, -< ≺, >- ≻, -<= ⪯, >-= ⪰, mlt ≪, mgt ≫, o+ ⊕, ox ⊗, o. ⊙, @ ∘, ^^ ∧, vv ∨, _|_ ⊥, TT ⊤, ** ∗, *** ⋆)
22. ✅ Blackboard bold sets, constants, ellipses & Greek variants (Tier 1.2 & 1.3: CC ℂ, NN ℕ, QQ ℚ, RR ℝ, ZZ ℤ, cdots ⋯, vdots ⋮, ddots ⋱, aleph ℵ, diamond ◇, square □, O/ ∅, varepsilon ɛ, vartheta ϑ, varphi ϕ)
23. ✅ Standard TeX command aliases (Tier 1.4: times ×, div ÷, pm ±, ne ≠, le ≤, ge ≥, lt <, gt >, infty ∞, partial ∂, nabla ∇, forall ∀, exists ∃, neg ¬, implies ⇒, iff ⇔, therefore ∴, because ∵, subset ⊂, supset ⊃, subseteq ⊆, supseteq ⊇)
24. ✅ Arrow variants, turnstiles, semidirect products & geometry (Tier 2.1 & 2.2: rarr →, larr ←, harr ↔, >-> ↣, ->> ↠, >->> ⤖, |-- ⊢, |== ⊨, |>< ⋉, ><| ⋊, |><| ⋈, /_ ∠, /_\\ △, frown ⌢)
25. ✅ Functional forms and N-ary big operators with limits (Tier 3.1 & 3.2: floor(...), ceil(...), bbb(...), nnn / bigcap ⋂, uuu / bigcup ⋃, ^^^ / bigwedge ⋀, vvv / bigbigvee ⋁)
26. ✅ Higher-order structural constructs (Tier 4.1, 4.2 & 4.3: overset, underset, ubrace/underbrace, obrace/overbrace, overarc, cancel, color)

## Testing Strategy

For each feature:
1. Add RED test showing expected MathML output
2. Extend grammar if new token needed
3. Update transformer to generate correct MathML
4. Verify GREEN - all tests pass
5. Commit with descriptive message

## Notes

- AsciiMath syntax is generally simpler than LaTeX
- Some LaTeX features may not have direct AsciiMath equivalents
- Focus on most commonly used mathematical notation first
- Grammar must handle operator precedence correctly
- Some symbols require special Unicode characters in output
