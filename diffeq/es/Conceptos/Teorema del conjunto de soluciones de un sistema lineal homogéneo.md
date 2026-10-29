---
id: homogeneous-system-solution-space
type: theorem
aliases: [teorema 4.2.1, las soluciones de un sistema homogéneo forman un espacio lineal]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=8]]", "[[Lec15-es#^s8]]", "[[Lec15.pdf#page=9]]", "[[Lec15-es#^s9]]"]
prereqs: ["[[Sistema lineal homogéneo]]"]
used_in: ["[[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]"]
status: verified
---
# Teorema del conjunto de soluciones de un sistema lineal homogéneo

> [!theorem] Teorema 4.2.1
> El conjunto de soluciones de un sistema lineal homogéneo es un espacio lineal. ([[Lec15.pdf#page=8|L15, diap. 8]])

^thm

> [!proof]- Demostración (pizarra)
> **①** $x(t)$ es solución del sistema lineal homogéneo $\dfrac{dx}{dt}=\mathbb{P}(t)x$, $x=(x_1,\dots,x_n)^T$, $\alpha\in\mathbb{R}^1$:
> $$
> \frac{d(\alpha x)}{dt}=\alpha\frac{dx}{dt}=\alpha(\mathbb{P}(t)x)=\mathbb{P}(t)(\alpha x)\ \Rightarrow\ (\alpha x)\ \text{es solución.}
> $$
> **②** $x_1,x_2$ son soluciones del sistema lineal homogéneo, es decir, $\dfrac{dx_1}{dt}=\mathbb{P}(t)x_1$, $\dfrac{dx_2}{dt}=\mathbb{P}(t)x_2$
> $$
> \Rightarrow\ \frac{d(x_1+x_2)}{dt}=\frac{dx_1}{dt}+\frac{dx_2}{dt}=\mathbb{P}(t)x_1+\mathbb{P}(t)x_2=\mathbb{P}(t)[x_1+x_2]\ \Rightarrow\ (x_1+x_2)\ \text{es solución.}\ ∎
> $$
> ([[Lec15.pdf#page=9|L15, diap. 9]])

^proof
