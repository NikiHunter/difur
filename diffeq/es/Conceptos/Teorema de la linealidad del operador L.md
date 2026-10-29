---
id: operator-l-linearity
type: theorem
aliases: [teorema 3.2.1, corolario 3.2.1, propiedades del operador L, las soluciones de una EDLH-n forman un espacio lineal]
tags: [ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=5]]", "[[Lec12-es#^s5]]"]
prereqs: ["[[Ecuación lineal homogénea de orden n]]"]
used_in: ["[[Teorema de las propiedades del wronskiano]]", "[[Teorema de la solución general de una EDLH-n]]"]
status: verified
---
# Teorema de la linealidad del operador L

> [!theorem] Teorema 3.2.1
> $L$ es un operador lineal.
>
> Anotación manuscrita: $x_1=x_1(t)\in C^n(a,b)$, $x_2=x_2(t)\in C^n(a,b)$, $\alpha\in\mathbb{R}$:
> $$
> \begin{cases}L(x_1+x_2)=L(x_1)+L(x_2)\\ L(\alpha x_1)=\alpha L(x_1)\end{cases}
> $$
> ([[Lec12.pdf#page=5|L12, diap. 5]])

^thm

> [!theorem] Corolario 3.2.1
> El conjunto de soluciones de una EDLH-$n$ es un espacio lineal. ([[Lec12.pdf#page=5|L12, diap. 5]])

^cor

> [!tip] Observación (diapositiva)
> Sean $x_1,\dots,x_l$ soluciones de la EDLH-$n$, $c_1,\dots,c_l\in\mathbb{R}$. Entonces $c_1x_1+\dots+c_lx_l$ también es solución de la EDLH-$n$. ([[Lec12.pdf#page=5|L12, diap. 5]])

> [!gap] Las diapositivas no dan la demostración del teorema 3.2.1
> La anotación manuscrita solo explica qué significa «operador lineal».
