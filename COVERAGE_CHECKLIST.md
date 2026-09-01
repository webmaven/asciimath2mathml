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
| Double integral | `\iint` | N/A (use `int int`) | ❌ |
| Triple integral | `\iiint` | N/A (use `int int int`) | ❌ |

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
| Parentheses matrix | `\begin{pmatrix}...\end{pmatrix}` | `((a,b),(c,d))` or special syntax | ❌ |
| Brackets matrix | `\begin{bmatrix}...\end{bmatrix}` | `[[a,b],[c,d]]` (already brackets) | ✅ |
| Braces matrix | `\begin{Bmatrix}...\end{Bmatrix}` | `{{a,b},{c,d}}` or special syntax | ❌ |
| Determinant | `\begin{vmatrix}...\end{vmatrix}` | `|(a,b),(c,d)|` or special syntax | ❌ |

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

### Special Symbols
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Infinity | `\infty` | `oo` | ✅ |
| Partial | `\partial` | `del` or `partial` | ❌ |
| Nabla | `\nabla` | `grad` or `nabla` | ❌ |
| Plus-minus | `\pm` | `+-` | ✅ |
| Minus-plus | `\mp` | `-+` | ✅ |
| Times | `\times` | `xx` | ✅ |
| Divide | `\div` | `-:` | ✅ |
| Centered dot | `\cdot` | `*` or `cdot` | ❌ |
| Not equal | `\neq` or `\ne` | `!=` | ✅ (operator) |
| Less than equal | `\leq` or `\le` | `<=` | ✅ (operator) |
| Greater than equal | `\geq` or `\ge` | `>=` | ✅ (operator) |
| Much less | `\ll` | `<<` | ❌ |
| Much greater | `\gg` | `>>` | ❌ |
| Approximately | `\approx` | `~~` | ✅ |
| Equivalent | `\equiv` | `-=` | ✅ |
| Proportional | `\propto` | `prop` | ❌ |
| Prime | `'` | `'` | ❌ |

### Arrows
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Right arrow | `\rightarrow` or `\to` | `->` | ✅ (operator) |
| Left arrow | `\leftarrow` or `\gets` | `<-` | ✅ |
| Left-right arrow | `\leftrightarrow` | `<->` | ✅ |
| Right arrow (implies) | `\Rightarrow` or `\implies` | `=>` | ✅ (operator) |
| Left arrow | `\Leftarrow` | `<=` (conflicts with ≤) | ❌ |
| Double arrow | `\Leftrightarrow` or `\iff` | `<=>` | ✅ |
| Up arrow | `\uparrow` | `uarr` | ❌ |
| Down arrow | `\downarrow` | `darr` | ❌ |
| Maps to | `\mapsto` | `|->` | ✅ |

### Set Theory
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Empty set | `\emptyset` or `\varnothing` | `O/` or `emptyset` | ❌ |
| Element of | `\in` | `in` | ❌ |
| Not element of | `\notin` | `!in` | ❌ |
| Contains | `\ni` | `ni` | ❌ |
| Subset | `\subset` | `sub` | ❌ |
| Superset | `\supset` | `sup` | ❌ |
| Subset or equal | `\subseteq` | `sube` | ❌ |
| Superset or equal | `\supseteq` | `supe` | ❌ |
| Intersection | `\cap` | `nn` or `cap` | ❌ |
| Union | `\cup` | `uu` or `cup` | ❌ |
| Set difference | `\setminus` | `\\` | ❌ |

### Logic
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| And | `\land` or `\wedge` | `and` | ✅ |
| Or | `\lor` or `\vee` | `or` | ✅ |
| Not | `\neg` or `\lnot` | `not` | ✅ |
| For all | `\forall` | `AA` | ✅ |
| Exists | `\exists` | `EE` | ✅ |
| Does not exist | `\nexists` | `!EE` | ❌ |
| Therefore | `\therefore` | `:.` | ✅ |
| Because | `\because` | `:'` | ✅ |

### Accents and Decorations
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Hat | `\hat{a}` | `hat a` | ❌ |
| Bar | `\bar{a}` | `bar a` | ❌ |
| Tilde | `\tilde{a}` | `tilde a` | ❌ |
| Dot | `\dot{a}` | `dot a` | ❌ |
| Double dot | `\ddot{a}` | `ddot a` | ❌ |
| Vector arrow | `\vec{a}` | `vec a` | ❌ |
| Underline | `\underline{a}` | `ul a` | ❌ |
| Overline | `\overline{a}` | `overline a` or `bar a` | ❌ |

### Text Styles
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Text mode | `\text{...}` | `text(...)` | ✅ |
| Bold | `\mathbf{...}` | `bb(...)` | ✅ |
| Italic | `\mathit{...}` | (default for identifiers) | ✅ |
| Roman | `\mathrm{...}` | `rm(...)` | ❌ |
| Calligraphic | `\mathcal{...}` | `cc(...)` | ✅ |
| Fraktur | `\mathfrak{...}` | `fr(...)` | ✅ |
| Typewriter | `\mathtt{...}` | `tt(...)` | ✅ |
| Sans-serif | `\mathsf{...}` | `sf(...)` | ❌ |
| Blackboard bold | `\mathbb{...}` | `bb(...)` (same as bold) | ✅ |

### Brackets and Delimiters
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Parentheses | `(...)` | `(...)` | ✅ |
| Brackets | `[...]` | `[...]` | ✅ |
| Braces | `\{...\}` | `{...}` | ✅ |
| Angle brackets | `\langle...\rangle` | `(:...:)` | ❌ |
| Floor | `\lfloor...\rfloor` | `|__...__| ` | ❌ |
| Ceiling | `\lceil...\rceil` | `|~...~|` | ❌ |
| Absolute value | `|...|` | `|...|` or `abs(...)` | ✅ |
| Norm | `\|...\|` | `||...||` | ❌ |

### Spacing
| Feature | LaTeX | AsciiMath | Status |
|---------|-------|-----------|--------|
| Thin space | `\,` | Use actual space | ✅ (automatic) |
| Medium space | `\:` | Use actual space | ✅ (automatic) |
| Thick space | `\;` | Use actual space | ✅ (automatic) |
| Quad | `\quad` | Use actual space | ✅ (automatic) |

## Priority Implementation Order

### High Priority (Common Usage)
1. ✅ Trigonometric functions (sin, cos, tan, cot, sec, csc, arcsin, arccos, arctan)
2. ✅ Hyperbolic functions (sinh, cosh, tanh, coth)
3. ✅ Special symbols (infinity `oo`, times `xx`, divide `-:`, approx `~~`, equiv `-=`)
4. ✅ Arrows (left arrow, bidirectional arrows, maps-to)
5. ❌ Partial (`del`), Nabla (`grad`)
6. ❌ Accents (hat, bar, vec, dot, ddot)

### Medium Priority (Mathematical Writing)
7. ❌ Set theory symbols (in, subset, union, intersection, empty set)
8. ❌ Logic symbols (does not exist `!EE`)
9. ❌ Prime notation for derivatives
10. ❌ Comparison operators (much less `<<`, much greater `>>`)

### Lower Priority (Advanced/Specialized)
11. ❌ Matrix variants (pmatrix, Bmatrix, vmatrix)
12. ❌ Floor/ceiling brackets
13. ❌ Advanced delimiters (angle brackets)
14. ❌ Additional text styles (sans-serif, roman)
15. ❌ Up/down arrows (uarr, darr)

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
