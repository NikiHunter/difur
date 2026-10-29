---
id: integrating-factor-method
type: method
aliases: ["μ(x)", "μ(y)", special cases of Theorem 1.3.4]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=15]]", "[[Lec03-en#^s15]]", "[[Lec03.pdf#page=20]]", "[[Lec03-en#^s20]]"]
prereqs: ["[[Theorem on existence of an integrating factor]]", "[[Equation in symmetric form]]", "[[Solving an exact equation]]"]
used_in: []
status: verified
---
# Integrating factor method

Applies to an [[Equation in symmetric form|equation in symmetric form]] (1.3.1) $m\,dx+n\,dy=0$, $m,n\in C^1(G)$: by definition, multiplying by an [[Integrating factor|integrating factor]] $\mu$ gives an exact equation. ([[Lec03.pdf#page=15|L3, sl. 15]])

> [!tip] Algorithm: in special cases Theorem 1.3.4 has a working form (board)
> 1. $w=x$:
> $$
> \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{-n}=f(x)\ \Rightarrow\ \mu=\mu(x)=e^{\int f(x)dx}.
> $$
> 2. $w=y$:
> $$
> \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m}=f(y)\ \Rightarrow\ \mu=\mu(y)=e^{\int f(y)dy}.
> $$
> ([[Lec03.pdf#page=20|L3, sl. 20]])

^algo

> [!external] Addition beyond the lecture material
> After $\mu$ is found, the equation $\mu m\,dx+\mu n\,dy=0$ is solved by the formulas [[Solving an exact equation|for an exact equation]].
> Status: needs-check; this is not in the slides.
