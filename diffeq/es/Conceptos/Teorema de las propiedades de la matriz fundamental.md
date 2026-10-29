---
id: fundamental-matrix-equation
type: theorem
aliases: [teorema 4.2.6, "dΦ/dt = P(t)Φ"]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=23]]", "[[Lec15-es#^s23]]", "[[Lec16.pdf#page=5]]", "[[Lec16-es#^s5]]"]
prereqs: ["[[Matriz fundamental]]"]
used_in: ["[[Método de Lagrange para sistemas lineales]]"]
status: verified
---
# Teorema de las propiedades de la matriz fundamental

Anotación manuscrita: $\dfrac{dx}{dt}=\mathbb{P}(t)x$, $x=x(t)\in\mathbb{R}^n$. ([[Lec15.pdf#page=23|L15, diap. 23]])

> [!theorem] Teorema 4.2.6
> $\Phi$ es una matriz fundamental $\quad\Rightarrow\quad\dfrac{d\Phi}{dt}=\mathbb{P}(t)\Phi$. ([[Lec15.pdf#page=23|L15, diap. 23]])

^thm

> [!proof]- Demostración (manuscrita, en la diapositiva)
> Sea $\Phi=(\varphi_1,\varphi_2,\dots,\varphi_n)$:
> $$
> \frac{d\Phi}{dt}=\Bigl(\frac{d\varphi_1}{dt}\ \ \frac{d\varphi_2}{dt}\ \dots\ \frac{d\varphi_n}{dt}\Bigr)=(\mathbb{P}(t)\varphi_1\ \ \mathbb{P}(t)\varphi_2\ \dots\ \mathbb{P}(t)\varphi_n)=\mathbb{P}(t)\Phi.\ ∎
> $$
> ([[Lec15.pdf#page=23|L15, diap. 23]])

^proof

Otra propiedad de la matriz fundamental es [[Fórmula de Ostrogradski–Liouville]] para $W(t)=\det\Phi(t)$ (§5, lección 16). ([[Lec16.pdf#page=5|L16, diap. 5]])
