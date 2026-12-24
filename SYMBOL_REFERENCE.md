# AsciiMath Symbol Reference

This document is the complete symbol reference for `asciimath2mathml`, mapping every supported AsciiMath input to its LaTeX equivalent and Presentation MathML output. Coverage is verified against the official [AsciiMath specification](https://asciimath.org/) and extended LaTeX aliases.

## Status Legend
- ✅ Implemented and tested (100% strict normalized XML equality)
- 🔄 In progress
- ❌ Not yet implemented

---

## 1. Core Elements

### Basic Elements
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Identifiers | `x`, `xyz` | `x`, `xyz` | `<mi>x</mi>`, `<mi>xyz</mi>` | ✅ |
| Numbers | `3`, `12.34`, `-5` | `3`, `12.34`, `-5` | `<mn>3</mn>`, `<mn>12.34</mn>`, `<mn>-5</mn>` | ✅ |
| Standard Operators | `+`, `-`, `*`, `=` | `+`, `-`, `*`, `=` | `<mo>+</mo>`, `<mo>-</mo>`, `<mo>*</mo>`, `<mo>=</mo>` | ✅ |
| Quoted Text | `"hello world"`, `"if "` | `\text{hello world}` | `<mtext>hello world</mtext>`, `<mrow><mtext>if</mtext><mspace width="1ex" /></mrow>` | ✅ |
| Grouping | `(a)`, `{a}` | `(a)`, `{a}` | `<mrow><mo>(</mo><mi>a</mi><mo>)</mo></mrow>` | ✅ |

### Scripts & Hierarchies
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Subscript | `a_b` | `a_b` | `<msub><mi>a</mi><mi>b</mi></msub>` | ✅ |
| Superscript | `a^b` | `a^b` | `<msup><mi>a</mi><mi>b</mi></msup>` | ✅ |
| Sub-Superscript | `a_b^c` | `a_b^c` | `<msubsup><mi>a</mi><mi>b</mi><mi>c</mi></msubsup>` | ✅ |
| Prime derivatives | `f'`, `f''`, `f'''` | `f'`, `f''`, `f'''` | `<msup><mi>f</mi><mo>′</mo></msup>`, `<msup><mi>f</mi><mo>″</mo></msup>`, `<msup><mi>f</mi><mo>‴</mo></msup>` | ✅ |

### Fractions and Roots
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Slash Fraction | `a / b` | `\frac{a}{b}` | `<mfrac><mi>a</mi><mi>b</mi></mfrac>` | ✅ |
| Inline Slash | `a // b` | `a / b` | `<mrow><mi>a</mi><mo>/</mo><mi>b</mi></mrow>` | ✅ |
| Functional Fraction | `frac(a)(b)` | `\frac{a}{b}` | `<mfrac><mi>a</mi><mi>b</mi></mfrac>` | ✅ |
| Square Root | `sqrt(x)` | `\sqrt{x}` | `<msqrt><mi>x</mi></msqrt>` | ✅ |
| N-th Root | `root(n)(x)` | `\sqrt[n]{x}` | `<mroot><mi>x</mi><mi>n</mi></mroot>` | ✅ |

---

## 2. Operators

### Relational Operators
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Equality | `=` | `=` | `<mo>=</mo>` | ✅ |
| Not Equal | `!=` or `ne` | `\ne`, `\neq` | `<mo>≠</mo>` | ✅ |
| Less Than | `<` or `lt` | `<` | `<mo>&lt;</mo>` | ✅ |
| Greater Than | `>` or `gt` | `>` | `<mo>&gt;</mo>` | ✅ |
| Less Than or Equal | `<=` or `le` | `\le`, `\leq` | `<mo>≤</mo>` | ✅ |
| Greater Than or Equal | `>=` or `ge` | `\ge`, `\geq` | `<mo>≥</mo>` | ✅ |
| Much Less Than | `<<` or `mlt` | `\ll` | `<mo>≪</mo>` | ✅ |
| Much Greater Than | `>>` or `mgt` | `\gg` | `<mo>≫</mo>` | ✅ |
| Precedes | `-<` or `prec` | `\prec` | `<mo>≺</mo>` | ✅ |
| Succeeds | `>-` or `succ` | `\succ` | `<mo>≻</mo>` | ✅ |
| Precedes or Equal | `-<=` or `preceq` | `\preceq` | `<mo>⪯</mo>` | ✅ |
| Succeeds or Equal | `>-=` or `succeq` | `\succeq` | `<mo>⪰</mo>` | ✅ |
| Approximately | `~~` or `approx` | `\approx` | `<mo>≈</mo>` | ✅ |
| Congruent / Approx Equal | `~=` or `cong` | `\cong` | `<mo>≅</mo>` | ✅ |
| Equivalent | `-=` or `equiv` | `\equiv` | `<mo>≡</mo>` | ✅ |
| Proportional | `prop` or `propto` | `\propto` | `<mo>∝</mo>` | ✅ |

### Binary, Arithmetic & Circled Operators
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Plus | `+` | `+` | `<mo>+</mo>` | ✅ |
| Minus | `-` | `-` | `<mo>-</mo>` | ✅ |
| Times (cross) | `xx` or `times` | `\times` | `<mo>×</mo>` | ✅ |
| Division | `-:` or `div` | `\div` | `<mo>÷</mo>` | ✅ |
| Plus-Minus | `+-` or `pm` | `\pm` | `<mo>±</mo>` | ✅ |
| Minus-Plus | `-+` | `\mp` | `<mo>∓</mo>` | ✅ |
| Centered Dot | `cdot` | `\cdot` | `<mo>⋅</mo>` | ✅ |
| Asterisk | `*` | `*` | `<mo>*</mo>` | ✅ |
| Asterisk operator | `**` or `ast` | `\ast` | `<mo>∗</mo>` | ✅ |
| Star operator | `***` or `star` | `\star` | `<mo>⋆</mo>` | ✅ |
| Function Composition | `@` or `circ` | `\circ` | `<mo>∘</mo>` | ✅ |
| Circled Plus | `o+` or `oplus` | `\oplus` | `<mo>⊕</mo>` | ✅ |
| Circled Minus | `o-` or `ominus` | `\ominus` | `<mo>⊖</mo>` | ✅ |
| Circled Times | `ox` or `otimes` | `\otimes` | `<mo>⊗</mo>` | ✅ |
| Circled Dot | `o.` or `odot` | `\odot` | `<mo>⊙</mo>` | ✅ |
| Diamond | `><` | `\diamond` | `<mo>⋄</mo>` | ✅ |

### N-ary Big Operators & Limits
| Feature | AsciiMath | LaTeX | MathML Output | Limits Markup | Status |
|---------|-----------|-------|---------------|---------------|:------:|
| Summation | `sum` | `\sum` | `<mo>∑</mo>` | `<munderover>` / `<munder>` | ✅ |
| Product | `prod` | `\prod` | `<mo>∏</mo>` | `<munderover>` / `<munder>` | ✅ |
| Integral | `int` | `\int` | `<mo>∫</mo>` | `<munderover>` / `<munder>` | ✅ |
| Contour Integral | `oint` | `\oint` | `<mo>∮</mo>` | `<munderover>` / `<munder>` | ✅ |
| Double Integral | `iint` | `\iint` | `<mo>∬</mo>` | `<munderover>` / `<munder>` | ✅ |
| Triple Integral | `iiint` | `\iiint` | `<mo>∭</mo>` | `<munderover>` / `<munder>` | ✅ |
| Limit | `lim` | `\lim` | `<mo>lim</mo>` | `<munder>` | ✅ |
| Big Intersection | `nnn` or `bigcap` | `\bigcap` | `<mo>⋂</mo>` | `<munderover>` / `<munder>` | ✅ |
| Big Union | `uuu` or `bigcup` | `\bigcup` | `<mo>⋃</mo>` | `<munderover>` / `<munder>` | ✅ |
| Big Wedge | `^^^` or `bigwedge` | `\bigwedge` | `<mo>⋀</mo>` | `<munderover>` / `<munder>` | ✅ |
| Big Vee | `vvv` or `bigvee` | `\bigvee` | `<mo>⋁</mo>` | `<munderover>` / `<munder>` | ✅ |

---

## 3. Logic & Set Theory

### Logic
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Logical And | `and`, `^^` or `wedge` | `\land`, `\wedge` | `<mo>∧</mo>` | ✅ |
| Logical Or | `or`, `vv` or `vee` | `\lor`, `\vee` | `<mo>∨</mo>` | ✅ |
| Logical Not | `not` or `neg` | `\neg`, `\lnot` | `<mo>¬</mo>` | ✅ |
| For All | `AA` or `forall` | `\forall` | `<mo>∀</mo>` | ✅ |
| Exists | `EE` or `exists` | `\exists` | `<mo>∃</mo>` | ✅ |
| Does Not Exist | `!EE` | `\nexists` | `<mo>∄</mo>` | ✅ |
| Top / True | `TT` or `top` | `\top` | `<mo>⊤</mo>` | ✅ |
| Bottom / False | `_|_` or `bot` | `\bot` | `<mo>⊥</mo>` | ✅ |
| Therefore | `:.` or `therefore` | `\therefore` | `<mo>∴</mo>` | ✅ |
| Because | `:'` or `because` | `\because` | `<mo>∵</mo>` | ✅ |
| Proves / Turnstile | `\|--` or `vdash` | `\vdash` | `<mo>⊢</mo>` | ✅ |
| Models / Double Turnstile | `\|==` or `models` | `\vDash`, `\models` | `<mo>⊨</mo>` | ✅ |
| Implies | `=>` or `implies` | `\Rightarrow`, `\implies` | `<mo>⇒</mo>` | ✅ |
| If and only if | `<=>` or `iff` | `\Leftrightarrow`, `\iff` | `<mo>⇔</mo>` | ✅ |

### Set Theory
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Element Of | `in` | `\in` | `<mo>∈</mo>` | ✅ |
| Not Element Of | `!in` or `notin` | `\notin` | `<mo>∉</mo>` | ✅ |
| Contains | `ni` | `\ni` | `<mo>∋</mo>` | ✅ |
| Subset | `sub` or `subset` | `\subset` | `<mo>⊂</mo>` | ✅ |
| Superset | `sup` or `supset` | `\supset` | `<mo>⊃</mo>` | ✅ |
| Subset or Equal | `sube` or `subseteq` | `\subseteq` | `<mo>⊆</mo>` | ✅ |
| Superset or Equal | `supe` or `supseteq` | `\supseteq` | `<mo>⊇</mo>` | ✅ |
| Intersection | `nn` or `cap` | `\cap` | `<mo>∩</mo>` | ✅ |
| Union | `uu` or `cup` | `\cup` | `<mo>∪</mo>` | ✅ |
| Set Difference | `\\` | `\setminus` | `<mo>∖</mo>` | ✅ |
| Empty Set | `emptyset` or `O/` | `\emptyset`, `\varnothing` | `<mo>∅</mo>` | ✅ |

---

## 4. Arrows & Relations

### Arrows
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Right Arrow | `->`, `rarr` or `rightarrow` | `\rightarrow`, `\to` | `<mo>→</mo>` | ✅ |
| Left Arrow | `<-`, `larr`, `leftarrow` or `gets` | `\leftarrow`, `\gets` | `<mo>←</mo>` | ✅ |
| Left-Right Arrow | `<->`, `harr` or `leftrightarrow` | `\leftrightarrow` | `<mo>↔</mo>` | ✅ |
| Right Arrow Tail | `>->` or `rightarrowtail` | `\rightarrowtail` | `<mo>↣</mo>` | ✅ |
| Two-Headed Right Arrow | `->>` or `twoheadrightarrow` | `\twoheadrightarrow` | `<mo>↠</mo>` | ✅ |
| Two-Headed Arrow Tail | `>->>` or `twoheadrightarrowtail` | `\twoheadrightarrowtail` | `<mo>⤖</mo>` | ✅ |
| Maps To | `\|->` | `\mapsto` | `<mo>↦</mo>` | ✅ |
| Up Arrow | `uarr` or `uparrow` | `\uparrow` | `<mo>↑</mo>` | ✅ |
| Down Arrow | `darr` or `downarrow` | `\downarrow` | `<mo>↓</mo>` | ✅ |
| Double Right Arrow | `=>`, `rArr`, `Rightarrow`, `implies` | `\Rightarrow` | `<mo>⇒</mo>` | ✅ |
| Double Left Arrow | `lArr` or `Leftarrow` | `\Leftarrow` | `<mo>⇐</mo>` | ✅ |
| Double Left-Right | `<=>`, `hArr`, `Leftrightarrow`, `iff` | `\Leftrightarrow` | `<mo>⇔</mo>` | ✅ |
| Double Up Arrow | `uArr` or `Uparrow` | `\Uparrow` | `<mo>⇑</mo>` | ✅ |
| Double Down Arrow | `dArr` or `Downarrow` | `\Downarrow` | `<mo>⇓</mo>` | ✅ |

### Semidirect Products & Geometry
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Left Semidirect Product | `\|><` or `ltimes` | `\ltimes` | `<mo>⋉</mo>` | ✅ |
| Right Semidirect Product | `><\|` or `rtimes` | `\rtimes` | `<mo>⋊</mo>` | ✅ |
| Bowtie | `\|><\|` or `bowtie` | `\bowtie` | `<mo>⋈</mo>` | ✅ |
| Angle | `/_` | `\angle` | `<mo>∠</mo>` | ✅ |
| Triangle | `/_\\` or `triangle` | `\triangle` | `<mo>△</mo>` | ✅ |
| Frown | `frown` | `\frown` | `<mo>⌢</mo>` | ✅ |

---

## 5. Constants, Ellipses & Letters

### Blackboard Bold Number Sets
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Complex Numbers | `CC` | `\mathbb{C}` | `<mi>ℂ</mi>` | ✅ |
| Natural Numbers | `NN` | `\mathbb{N}` | `<mi>ℕ</mi>` | ✅ |
| Rational Numbers | `QQ` | `\mathbb{Q}` | `<mi>ℚ</mi>` | ✅ |
| Real Numbers | `RR` | `\mathbb{R}` | `<mi>ℝ</mi>` | ✅ |
| Integers | `ZZ` | `\mathbb{Z}` | `<mi>ℤ</mi>` | ✅ |

### Constants & Ellipses
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Infinity | `oo` or `infty` | `\infty` | `<mo>∞</mo>` | ✅ |
| Partial Derivative | `del` or `partial` | `\partial` | `<mo>∂</mo>` | ✅ |
| Nabla / Gradient | `grad` or `nabla` | `\nabla` | `<mo>∇</mo>` | ✅ |
| Aleph | `aleph` | `\aleph` | `<mo>ℵ</mo>` | ✅ |
| Reduced Planck Constant | `hbar` | `\hbar` | `<mo>ℏ</mo>` | ✅ |
| Dagger / Double Dagger | `dag`, `ddag` | `\dagger`, `\ddagger` | `<mo>†</mo>`, `<mo>‡</mo>` | ✅ |
| Quad / Double-Quad Space | `quad`, `qquad` | `\quad`, `\qquad` | `<mspace width="1em" />`, `<mspace width="2em" />` | ✅ |
| Diamond Shape | `diamond` | `\diamond` | `<mo>◇</mo>` | ✅ |
| Square Shape | `square` | `\square` | `<mo>□</mo>` | ✅ |
| Centered Ellipsis | `cdots` | `\cdots` | `<mo>⋯</mo>` | ✅ |
| Vertical Ellipsis | `vdots` | `\vdots` | `<mo>⋮</mo>` | ✅ |
| Diagonal Ellipsis | `ddots` | `\ddots` | `<mo>⋱</mo>` | ✅ |

### Greek Alphabet & Variants
| Feature | AsciiMath | MathML Output | Status |
|---------|-----------|---------------|:------:|
| Lowercase (`alpha` .. `omega`) | `alpha`, `beta`, `gamma`, `delta`, `epsilon`, `zeta`, `eta`, `theta`, `iota`, `kappa`, `lambda`, `mu`, `nu`, `xi`, `pi`, `rho`, `sigma`, `tau`, `upsilon`, `phi`, `chi`, `psi`, `omega` | `<mi>α</mi>` .. `<mi>ω</mi>` | ✅ |
| Uppercase Greek | `Gamma`, `Delta`, `Theta`, `Lambda`, `Xi`, `Pi`, `Sigma`, `Phi`, `Psi`, `Omega` | `<mi>Γ</mi>` .. `<mi>Ω</mi>` | ✅ |
| Greek variant: varepsilon | `varepsilon` | `<mi>ɛ</mi>` | ✅ |
| Greek variant: vartheta | `vartheta` | `<mi>ϑ</mi>` | ✅ |
| Greek variant: varphi | `varphi` | `<mi>ϕ</mi>` | ✅ |

---

## 6. Functions

### Trigonometric & Hyperbolic Functions
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Sine | `sin` | `\sin` | `<mo>sin</mo>` | ✅ |
| Cosine | `cos` | `\cos` | `<mo>cos</mo>` | ✅ |
| Tangent | `tan` | `\tan` | `<mo>tan</mo>` | ✅ |
| Cotangent | `cot` | `\cot` | `<mo>cot</mo>` | ✅ |
| Secant | `sec` | `\sec` | `<mo>sec</mo>` | ✅ |
| Cosecant | `csc` | `\csc` | `<mo>csc</mo>` | ✅ |
| Arcsine / Arccosine / Arctangent | `arcsin`, `arccos`, `arctan` | `\arcsin`, `\arccos`, `\arctan` | `<mo>arcsin</mo>`, `<mo>arccos</mo>`, `<mo>arctan</mo>` | ✅ |
| Arcsecant / Arccosecant / Arccotangent | `arcsec`, `arccsc`, `arccot` | `\operatorname{arcsec}`, … | `<mo>arcsec</mo>`, `<mo>arccsc</mo>`, `<mo>arccot</mo>` | ✅ |
| Hyperbolic sine / cosine / tangent | `sinh`, `cosh`, `tanh` | `\sinh`, `\cosh`, `\tanh` | `<mo>sinh</mo>`, `<mo>cosh</mo>`, `<mo>tanh</mo>` | ✅ |
| Hyperbolic secant / cosecant / cotangent | `sech`, `csch`, `coth` | `\operatorname{sech}`, `\operatorname{csch}`, `\coth` | `<mo>sech</mo>`, `<mo>csch</mo>`, `<mo>coth</mo>` | ✅ |

### Logarithmic, Exponential & Standard Functions
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Natural log | `ln` | `\ln` | `<mo>ln</mo>` | ✅ |
| Logarithm | `log` | `\log` | `<mo>log</mo>` | ✅ |
| Exponential | `exp` | `\exp` | `<mo>exp</mo>` | ✅ |
| Determinant | `det` | `\det` | `<mo>det</mo>` | ✅ |
| Dimension | `dim` | `\dim` | `<mo>dim</mo>` | ✅ |
| Modulo | `mod` | `\bmod` | `<mo>mod</mo>` | ✅ |
| Greatest Common Divisor | `gcd` | `\gcd` | `<mo>gcd</mo>` | ✅ |
| Least Common Multiple | `lcm` | `\operatorname{lcm}` | `<mo>lcm</mo>` | ✅ |
| Infimum / Lub / Glb | `inf`, `lub`, `glb` | `\inf`, `\operatorname{lub}`, `\operatorname{glb}` | `<mo>inf</mo>`, `<mo>lub</mo>`, `<mo>glb</mo>` (`<munder>`) | ✅ |
| Minimum / Maximum | `min`, `max` | `\min`, `\max` | `<mo>min</mo>`, `<mo>max</mo>` (`<munder>`) | ✅ |

---

## 7. Matrices & Tables

| Feature | AsciiMath | MathML Output | Status |
|---------|-----------|---------------|:------:|
| Bracketed Matrix | `[[a, b], [c, d]]` | `<mrow><mo>[</mo><mtable><mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr><mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr></mtable><mo>]</mo></mrow>` | ✅ |
| Parenthesized Matrix | `((a, b), (c, d))` | `<mrow><mo>(</mo><mtable><mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr><mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr></mtable><mo>)</mo></mrow>` | ✅ |
| Braced Matrix | `{{a, b}, {c, d}}` | `<mrow><mo>{</mo><mtable><mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr><mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr></mtable><mo>}</mo></mrow>` | ✅ |
| Determinant / Vertical Bars | `\|(a, b), (c, d)\|` or `\|[a, b], [c, d]\|` | `<mrow><mo>\|</mo><mtable><mtr><mtd><mi>a</mi></mtd><mtd><mi>b</mi></mtd></mtr><mtr><mtd><mi>c</mi></mtd><mtd><mi>d</mi></mtd></mtr></mtable><mo>\|</mo></mrow>` | ✅ |
| Piecewise / Asymmetric Cases | `{(1, x >= 0), (0, x < 0):}` | `<mrow><mo>{</mo><mtable>…</mtable></mrow>` | ✅ |

---

## 8. Delimiters, Fences & Accents

### Brackets & Delimiters
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Parentheses | `(x)` | `(x)` | `<mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow>` | ✅ |
| Square Brackets | `[x]` | `[x]` | `<mrow><mo>[</mo><mi>x</mi><mo>]</mo></mrow>` | ✅ |
| Braces | `{x}` | `\{x\}` | `<mrow><mo>{</mo><mi>x</mi><mo>}</mo></mrow>` | ✅ |
| Angle Brackets | `(:x:)` | `\langle x \rangle` | `<mrow><mo>⟨</mo><mi>x</mi><mo>⟩</mo></mrow>` | ✅ |
| Invisible Fence | `{:x:}` | - | `<mrow><mi>x</mi></mrow>` | ✅ |
| Absolute Value | `\|x\|` or `abs(x)` | `\|x\|` | `<mrow><mo>\|</mo><mi>x</mi><mo>\|</mo></mrow>` | ✅ |
| Norm | `\|\|x\|\|` or `norm(x)` | `\|\|x\|\|` | `<mrow><mo>∥</mo><mi>x</mi><mo>∥</mo></mrow>` | ✅ |
| Floor | `\|__x__\|` or `floor(x)` | `\lfloor x \rfloor` | `<mrow><mo>⌊</mo><mi>x</mi><mo>⌋</mo></mrow>` | ✅ |
| Ceiling | `\|~x~\|` or `ceil(x)` | `\lceil x \rceil` | `<mrow><mo>⌈</mo><mi>x</mi><mo>⌉</mo></mrow>` | ✅ |

### Accents & Decorations
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Hat | `hat x` | `\hat{x}` | `<mover><mi>x</mi><mo>̂</mo></mover>` | ✅ |
| Bar / Overline | `bar x` | `\bar{x}` | `<mover><mi>x</mi><mo>̄</mo></mover>` | ✅ |
| Tilde | `tilde x` | `\tilde{x}` | `<mover><mi>x</mi><mo>̃</mo></mover>` | ✅ |
| Dot | `dot x` | `\dot{x}` | `<mover><mi>x</mi><mo>̇</mo></mover>` | ✅ |
| Double Dot | `ddot x` | `\ddot{x}` | `<mover><mi>x</mi><mo>̈</mo></mover>` | ✅ |
| Vector Arrow | `vec x` | `\vec{x}` | `<mover><mi>x</mi><mo>⃗</mo></mover>` | ✅ |
| Underline | `ul x` | `\underline{x}` | `<munder><mi>x</mi><mo>̱</mo></munder>` | ✅ |

### Font Commands & Styles
| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Text Mode | `text(hello)` or `"hello"` | `\text{hello}` | `<mtext>hello</mtext>` | ✅ |
| Bold Font | `bb(x)` or `mathbf(x)` | `\mathbf{x}` | `<mstyle mathvariant="bold"><mi>x</mi></mstyle>` | ✅ |
| Blackboard Bold | `bbb(x)` or `mathbb(x)` | `\mathbb{x}` | `<mstyle mathvariant="double-struck"><mi>x</mi></mstyle>` | ✅ |
| Roman / Upright | `rm(x)` | `\mathrm{x}` | `<mstyle mathvariant="normal"><mi>x</mi></mstyle>` | ✅ |
| Sans-Serif | `sf(x)` or `mathsf(x)` | `\mathsf{x}` | `<mstyle mathvariant="sans-serif"><mi>x</mi></mstyle>` | ✅ |
| Calligraphic / Script | `cc(x)` or `mathcal(x)` | `\mathcal{x}` | `<mstyle mathvariant="script"><mi>x</mi></mstyle>` | ✅ |
| Fraktur | `fr(x)` or `mathfrak(x)` | `\mathfrak{x}` | `<mstyle mathvariant="fraktur"><mi>x</mi></mstyle>` | ✅ |
| Typewriter / Monospace | `tt(x)` or `mathtt(x)` | `\mathtt{x}` | `<mstyle mathvariant="monospace"><mi>x</mi></mstyle>` | ✅ |

---

## 9. Higher-Order Structural Constructs

| Feature | AsciiMath | LaTeX | MathML Output | Status |
|---------|-----------|-------|---------------|:------:|
| Overset | `overset(top)(base)` | `\overset{top}{base}` | `<mover><mi>base</mi><mi>top</mi></mover>` | ✅ |
| Underset | `underset(bottom)(base)` | `\underset{bottom}{base}` | `<munder><mi>base</mi><mi>bottom</mi></munder>` | ✅ |
| Underbrace | `ubrace(expr)` or `underbrace(expr)` | `\underbrace{expr}` | `<munder><mi>expr</mi><mo>⏟</mo></munder>` | ✅ |
| Overbrace | `obrace(expr)` or `overbrace(expr)` | `\overbrace{expr}` | `<mover><mi>expr</mi><mo>⏞</mo></mover>` | ✅ |
| Overarc | `overarc(expr)` or `overparen(expr)` | `\overarc{expr}`, `\overparen{expr}` | `<mover><mi>expr</mi><mo>⌒</mo></mover>` | ✅ |
| Strikeout / Cancel | `cancel(expr)` | `\cancel{expr}` | `<menclose notation="updiagonalstrike"><mi>expr</mi></menclose>` | ✅ |
| Color Styling | `color(red)(expr)` | `\textcolor{red}{expr}` | `<mstyle mathcolor="red"><mi>expr</mi></mstyle>` | ✅ |
| Stackrel | `stackrel(top)(base)` | `\stackrel{top}{base}` | `<mover><mi>base</mi><mi>top</mi></mover>` | ✅ |

---

## Summary of Priority Implementation Roadmap

1. ✅ **Core and Arithmetic**: Baseline variables, numbers, operators, fractions, roots, matrices.
2. ✅ **Functions & Accents**: Trigonometric, hyperbolic, logarithms, standard accents, derivatives.
3. ✅ **Tier 1 - Relational & Binary Operators**: `!=` (≠), `~=` (≅), `-<` (≺), `>-` (≻), `-<=` (⪯), `>-=` (⪰), `mlt` (≪), `mgt` (≫), `o+` (⊕), `ox` (⊗), `o.` (⊙), `@` (∘), `^^` (∧), `vv` (∨), `_|_` (⊥), `TT` (⊤), `**` (∗), `***` (⋆).
4. ✅ **Tier 1 - Sets, Constants & Greek**: `CC` (ℂ), `NN` (ℕ), `QQ` (ℚ), `RR` (ℝ), `ZZ` (ℤ), `cdots` (⋯), `vdots` (⋮), `ddots` (⋱), `aleph` (ℵ), `diamond` (◇), `square` (□), `O/` (∅), `varepsilon` (ɛ), `vartheta` (ϑ), `varphi` (ϕ).
5. ✅ **Tier 1 - Standard TeX Aliases**: `times` (×), `div` (÷), `pm` (±), `ne` (≠), `le` (≤), `ge` (≥), `lt` (<), `gt` (>), `infty` (∞), `partial` (∂), `nabla` (∇), `forall` (∀), `exists` (∃), `neg` (¬), `implies` (⇒), `iff` (⇔), `therefore` (∴), `because` (∵), `subset` (⊂), `supset` (⊃), `subseteq` (⊆), `supseteq` (⊇).
6. ✅ **Tier 2 - Arrows & Geometry**: `rarr` (→), `larr` (←), `harr` (↔), `>->` (↣), `->>` (↠), `>->>` (⤖), `|--` (⊢), `|==` (⊨), `|><` (⋉), `><|` (⋊), `|><|` (⋈), `/_` (∠), `/_\\` (△), `frown` (⌢).
7. ✅ **Tier 3 - Functional Forms & Big Operators**: `floor(...)` (⌊...⌋), `ceil(...)` (⌈...⌉), `bbb(...)` (double-struck), `nnn`/`bigcap` (⋂), `uuu`/`bigcup` (⋃), `^^^`/`bigwedge` (⋀), `vvv`/`bigvee` (⋁) with limit placement under/over.
8. ✅ **Tier 4 - Higher-Order Structural Constructs**: `overset`, `underset`, `ubrace`/`underbrace`, `obrace`/`overbrace`, `overarc`, `cancel`, `color`.
9. ✅ **Full AsciiMath.org TeX Alternative Aliases & LaTeX Font Commands**:
   - Logic/Lattice: `bot` (⊥), `top` (⊤), `vdash` (⊢), `models` (⊨), `wedge` (∧), `vee` (∨).
   - Binary/Relational: `circ` (∘), `oplus` (⊕), `otimes` (⊗), `odot` (⊙), `ltimes` (⋉), `rtimes` (⋊), `bowtie` (⋈), `approx` (≈), `cong` (≅), `equiv` (≡), `propto` (∝), `prec` (≺), `succ` (≻), `preceq` (⪯), `succeq` (⪰), `ast` (∗), `star` (⋆), `triangle` (△).
   - Arrows: `rightarrow` (→), `leftarrow` (←), `leftrightarrow` (↔), `uparrow` (↑), `downarrow` (↓), `gets` (←), `rightarrowtail` (↣), `twoheadrightarrow` (↠), `twoheadrightarrowtail` (⤖).
   - Font style aliases: `mathbf`, `mathbb`, `mathcal`, `mathtt`, `mathfrak`, `mathsf`.
   - Overarc alias: `overparen`.
