---
id: determinant-derivative-lemma
type: lemma
aliases: [lema 4.5.1, derivada de un determinante]
tags: [ode/liouville]
sources: ["[[Lec16.pdf#page=6]]", "[[Lec16-es#^s6]]", "[[Lec16.pdf#page=7]]", "[[Lec16-es#^s7]]"]
prereqs: []
used_in: ["[[Fórmula de Ostrogradski–Liouville]]"]
status: verified
---
# Lema de la derivada de un determinante

> [!tip] Observación (diapositiva)
> Consideremos el determinante
> $$
> \Delta(t)=\begin{vmatrix}a_{11}(t)&\dots&a_{1n}(t)\\ \dots&\dots&\dots\\ a_{n1}(t)&\dots&a_{nn}(t)\end{vmatrix}.
> $$
> ([[Lec16.pdf#page=6|L16, diap. 6]])

> [!theorem] Lema 4.5.1
> $$
> \frac{d}{dt}\Delta(t)=\begin{vmatrix}\dot a_{11}(t)&\dots&\dot a_{1n}(t)\\ \dots&\dots&\dots\\ a_{n1}(t)&\dots&a_{nn}(t)\end{vmatrix}+\dots+\begin{vmatrix}a_{11}(t)&\dots&a_{1n}(t)\\ \dots&\dots&\dots\\ \dot a_{n1}(t)&\dots&\dot a_{nn}(t)\end{vmatrix}
> $$
> ([[Lec16.pdf#page=6|L16, diap. 6]])

^thm

> [!proof]- Demostración (pizarra)
> $$
> \Delta(t)=\sum_{i_1\dots i_n}(-1)^{\sigma(i_1\dots i_n)}a_{1i_1}a_{2i_2}\dots a_{ni_n},
> $$
> aquí $\sigma$ es la paridad de la permutación. Entonces
> $$
> \dot\Delta(t)=\sum_{i_1\dots i_n}(-1)^{\sigma(i_1\dots i_n)}\bigl[\dot a_{1i_1}a_{2i_2}\dots a_{ni_n}+a_{1i_1}\dot a_{2i_2}\dots a_{ni_n}+\dots+a_{1i_1}a_{2i_2}\dots\dot a_{ni_n}\bigr].\ ∎
> $$
> ([[Lec16.pdf#page=7|L16, diap. 7]])

^proof

> [!gap] El último paso no está desarrollado
> En la pizarra no se dice explícitamente que el $k$-ésimo grupo de términos del corchete es el desarrollo del determinante con la $k$-ésima fila derivada.
