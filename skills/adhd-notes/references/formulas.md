# Formulas

How to write maths and chemistry so that Notion renders them, and the formula card of a topic that has a formula. Notion draws maths with KaTeX, so use only commands KaTeX supports.

## Contents

- The rules
- Commands never to use
- One example of each form
- The formula card

## The rules

- **Inline maths** is `$...$` inside the sentence.
- **Display maths** has `$$` alone on the line above and alone on the line below.
- Never write `\(...\)`, `\[...\]`, or `$$...$$` on one line. Notion shows these as raw code.
- **Every command goes inside maths.** A command such as `\frac` outside `$...$` or a display block shows as raw text.
- **Several lines lined up** at the `=` use `aligned` inside a display block, never `align` or `align*`.
- **Chemistry** uses `\ce{...}`.
- **Units and words** inside maths use `\text{...}`, with a small space before a unit: `0.5\ \text{A}`.
- **A matrix** uses `pmatrix` (round brackets) or `bmatrix` (square brackets).
- **In a table cell**, maths is inline `$...$`, never a display block. Write an absolute value there as `\lvert x \rvert`, because a `|` would end the cell.
- **`\boxed{...}`** frames the result a derivation ends on, once per derivation. The result of a worked example goes in green text instead (see the formula card).

## Commands never to use

| Never use | Write instead |
| --- | --- |
| `\label`, `\ref`, `\eqref` | point to the equation in words, such as "the equation above" |
| `\DeclareMathOperator` | `\operatorname{name}` where the name is used |
| `\mbox`, `\textsc` | `\text{...}` |
| `eqnarray` | `aligned` |
| `\hfill` | nothing: leave the space out |
| `\cline`, `\multicolumn` | a plain table outside maths |
| `\require` | nothing: `\ce{...}` works without it |
| `\href` | nothing: maths holds no links |
| `\includegraphics` | a picture you draw, upload and place (see diagrams.md) |

## One example of each form

Inline:

```text
Average speed is $v = \frac{d}{t}$, the distance divided by the time.
```

Display:

```text
In a right-angled triangle with hypotenuse $c$:

$$
a^2 + b^2 = c^2
$$
```

Several aligned lines:

```text
$$
\begin{aligned}
3x + 4 &= 19 \\
3x &= 15 \\
x &= 5
\end{aligned}
$$
```

Chemistry:

```text
$$
\ce{CH4 + 2O2 -> CO2 + 2H2O}
$$
```

A matrix:

```text
$$
\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}
\begin{pmatrix} 5 \\ 6 \end{pmatrix}
=
\begin{pmatrix} 17 \\ 39 \end{pmatrix}
$$
```

A boxed result: the quadratic formula, where completing the square ends:

```text
$$
\boxed{x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}}
$$
```

## The formula card

Where a topic has a formula, it gets a formula card: part 7 of the running order (see page-style.md). The card holds, in this order:

1. **The equation**, as display maths.
2. **Each symbol** on its own list line: the symbol in inline maths, what it means, and its unit. A symbol with no unit says so.
3. **One worked example** with real numbers and their units.
4. **The result**, in green.

The card is plain: no story, joke or analogy inside it, and every symbol keeps its real name. The casual voice sits at most in one line above the card.

```text
Know any two, and you get the third 👇

$$
V = IR
$$

- $V$: the voltage across the resistor, in volts (V)
- $I$: the current through the resistor, in amperes (A)
- $R$: the resistance of the resistor, in ohms (Ω)

<b>Worked example:</b> a current of 0.5 A flows through a 12 Ω resistor. What is the voltage across it?

$$
V = IR = 0.5\ \text{A} \times 12\ \Omega = 6\ \text{V}
$$

<span color="green">The voltage across the resistor is 6 V.</span>
```
