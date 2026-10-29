---
id: example-lagrange-n2
type: example
aliases: ["x'' + p1(t)x' + p2(t)x = f(t)", variation of constants for n = 2]
tags: [ode/linear-inhomogeneous]
sources: ["[[Lec12.pdf#page=7]]", "[[Lec12-en#^s7]]", "[[Lec14.pdf#page=9]]", "[[Lec14-en#^s9]]"]
prereqs: ["[[Lagrange's method]]", "[[Wronskian]]"]
used_in: []
status: verified
---
# Example — Lagrange's method for n = 2

> [!example] Example (board)
> $x''+p_1(t)x'+p_2(t)x=f(t)$; $x_1,x_2$ is an FSS of the homogeneous equation.
> $$
> \begin{cases}x_1\alpha_1'+x_2\alpha_2'=0\\ x_1'\alpha_1'+x_2'\alpha_2'=f(t)\end{cases}
> \ \Rightarrow\ \alpha_1'(t)=-\frac{x_2f(t)}{W[x_1x_2]},\qquad\alpha_2'(t)=+\frac{x_1f(t)}{W[x_1x_2]}
> $$
> (the sign of $\alpha_2'$ and $\alpha_2$ is corrected — ⟦M-L14P09⟧)
> $$
> \Rightarrow\ \alpha_1(t)=-\int\frac{x_2f(t)}{W[x_1,x_2]}dt+C_1,\qquad\alpha_2(t)=+\int\frac{x_1f(t)}{W[x_1,x_2]}dt+C_2.
> $$
> ([[Lec14.pdf#page=9|L14, sl. 9]])

^example

> [!warning] ⟦M-L14P09⟧ Sign of $\alpha_2'$ (fix adopted, marked)
> On the board: $\alpha_2'(t)=-\dfrac{x_1f(t)}{W[x_1x_2]}$ and $\alpha_2(t)=-\displaystyle\int\frac{x_1f(t)}{W[x_1,x_2]}dt+C_2$. By Cramer's rule with $W[x_1,x_2]=x_1x_2'-x_2x_1'$ (the Wronskian of [[Wronskian|Definition 3.2.1]] written out) one gets $\alpha_1'=-\dfrac{x_2f}{W}$, $\alpha_2'=+\dfrac{x_1f}{W}$; the corrected sign is written above. ([[Lec14.pdf#page=9|L14, sl. 9]], [[Lec12.pdf#page=7|L12, sl. 7]])
