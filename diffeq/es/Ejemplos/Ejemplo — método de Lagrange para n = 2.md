---
id: example-lagrange-n2
type: example
aliases: ["x'' + p1(t)x' + p2(t)x = f(t)", variación de constantes para n = 2]
tags: [ode/linear-inhomogeneous]
sources: ["[[Lec12.pdf#page=7]]", "[[Lec12-es#^s7]]", "[[Lec14.pdf#page=9]]", "[[Lec14-es#^s9]]"]
prereqs: ["[[Método de Lagrange]]", "[[Wronskiano]]"]
used_in: []
status: verified
---
# Ejemplo — método de Lagrange para n = 2

> [!example] Ejemplo (pizarra)
> $x''+p_1(t)x'+p_2(t)x=f(t)$; $x_1,x_2$ es un SFS de la ecuación homogénea.
> $$
> \begin{cases}x_1\alpha_1'+x_2\alpha_2'=0\\ x_1'\alpha_1'+x_2'\alpha_2'=f(t)\end{cases}
> \ \Rightarrow\ \alpha_1'(t)=-\frac{x_2f(t)}{W[x_1x_2]},\qquad\alpha_2'(t)=+\frac{x_1f(t)}{W[x_1x_2]}
> $$
> (el signo de $\alpha_2'$ y $\alpha_2$ está corregido — ⟦M-L14P09⟧)
> $$
> \Rightarrow\ \alpha_1(t)=-\int\frac{x_2f(t)}{W[x_1,x_2]}dt+C_1,\qquad\alpha_2(t)=+\int\frac{x_1f(t)}{W[x_1,x_2]}dt+C_2.
> $$
> ([[Lec14.pdf#page=9|L14, diap. 9]])

^example

> [!warning] ⟦M-L14P09⟧ Signo de $\alpha_2'$ (corrección aceptada, marcada)
> En la pizarra: $\alpha_2'(t)=-\dfrac{x_1f(t)}{W[x_1x_2]}$ y $\alpha_2(t)=-\displaystyle\int\frac{x_1f(t)}{W[x_1,x_2]}dt+C_2$. Por la regla de Cramer con $W[x_1,x_2]=x_1x_2'-x_2x_1'$ (el wronskiano de la [[Wronskiano|definición 3.2.1]] desarrollado) se obtiene $\alpha_1'=-\dfrac{x_2f}{W}$, $\alpha_2'=+\dfrac{x_1f}{W}$; arriba está escrito el signo corregido. ([[Lec14.pdf#page=9|L14, diap. 9]], [[Lec12.pdf#page=7|L12, diap. 7]])
