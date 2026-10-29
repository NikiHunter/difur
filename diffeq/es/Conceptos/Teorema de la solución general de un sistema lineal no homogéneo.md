---
id: inhomogeneous-system-general-solution
type: theorem
aliases: [teorema 4.3.1, "x(t) = Φ(t)c + φ(t)"]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=18]]", "[[Lec15-es#^s18]]", "[[Lec15.pdf#page=24]]", "[[Lec15-es#^s24]]", "[[Lec15.pdf#page=25]]", "[[Lec15-es#^s25]]"]
prereqs: ["[[Sistema lineal no homogéneo]]", "[[Teorema de la solución general de un sistema lineal homogéneo]]"]
used_in: ["[[Método de Lagrange para sistemas lineales]]"]
status: verified
---
# Teorema de la solución general de un sistema lineal no homogéneo

> [!theorem] Teorema 4.3.1
> Sea $\varphi(t)$ una solución del sistema (4.3.1) y sea $\Phi(t)$ una matriz fundamental del sistema homogéneo (4.3.2).
>
> Entonces para toda solución $x(t)$ del sistema (4.3.1) *existe un único* vector $c\in\mathbb{R}^n$ tal que
> $$
> x(t)=\Phi(t)c+\varphi(t).
> $$
> ([[Lec15.pdf#page=24|L15, diap. 24]])

^thm

> [!proof]- Demostración (pizarra)
> Sea $x(t)$ una solución arbitraria del sistema lineal no homogéneo $\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)$, y sea $\varphi(t)$ una solución particular del sistema lineal no homogéneo $\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)$:
> $$
> \left.\begin{array}{l}\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)\\[2mm] \dfrac{d\varphi}{dt}=\mathbb{P}(t)\varphi+Q(t)\end{array}\right\}\Rightarrow\ \frac{d(x-\varphi)}{dt}=\mathbb{P}(t)\cdot(x-\varphi)
> \ \Rightarrow\ \exists!\,c\in\mathbb{R}^n:\ x-\varphi=\Phi(t)c.\ ∎
> $$
> ([[Lec15.pdf#page=25|L15, diap. 25]])

^proof

> [!tip] En qué se apoya el último paso
> La última implicación aplica el [[Teorema de la solución general de un sistema lineal homogéneo|teorema 4.2.4]] a la solución $x-\varphi$ del sistema homogéneo (la pizarra no cita la referencia). ([[Lec15.pdf#page=25|L15, diap. 25]], [[Lec15.pdf#page=18|diap. 18]])
