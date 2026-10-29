---
id: integrating-factor-method
type: method
aliases: ["μ(x)", "μ(y)", casos particulares del teorema 1.3.4]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=15]]", "[[Lec03-es#^s15]]", "[[Lec03.pdf#page=20]]", "[[Lec03-es#^s20]]"]
prereqs: ["[[Teorema de existencia de un factor integrante]]", "[[Ecuación en forma simétrica]]", "[[Resolución de la ecuación exacta]]"]
used_in: []
status: verified
---
# Método del factor integrante

Se aplica a una [[Ecuación en forma simétrica|ecuación en forma simétrica]] (1.3.1) $m\,dx+n\,dy=0$, $m,n\in C^1(G)$: por definición, al multiplicar por un [[Factor integrante|factor integrante]] $\mu$ se obtiene una ecuación exacta. ([[Lec03.pdf#page=15|L3, diap. 15]])

> [!tip] Algoritmo: en casos particulares el teorema 1.3.4 tiene una forma práctica (pizarra)
> 1. $w=x$:
> $$
> \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{-n}=f(x)\ \Rightarrow\ \mu=\mu(x)=e^{\int f(x)dx}.
> $$
> 2. $w=y$:
> $$
> \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m}=f(y)\ \Rightarrow\ \mu=\mu(y)=e^{\int f(y)dy}.
> $$
> ([[Lec03.pdf#page=20|L3, diap. 20]])

^algo

> [!external] Complemento fuera del material de las clases
> Una vez hallado $\mu$, la ecuación $\mu m\,dx+\mu n\,dy=0$ se resuelve con las fórmulas [[Resolución de la ecuación exacta|de la ecuación exacta]].
> Estado: needs-check; esto no aparece en las diapositivas.
