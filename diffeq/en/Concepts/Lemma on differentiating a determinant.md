---
id: determinant-derivative-lemma
type: lemma
aliases: [Lemma 4.5.1, derivative of a determinant]
tags: [ode/liouville]
sources: ["[[Lec16.pdf#page=6]]", "[[Lec16-en#^s6]]", "[[Lec16.pdf#page=7]]", "[[Lec16-en#^s7]]"]
prereqs: []
used_in: ["[[Ostrogradsky–Liouville formula]]"]
status: verified
---
# Lemma on differentiating a determinant

> [!tip] Remark (slide)
> Consider the determinant
> $$
> \Delta(t)=\begin{vmatrix}a_{11}(t)&\dots&a_{1n}(t)\\ \dots&\dots&\dots\\ a_{n1}(t)&\dots&a_{nn}(t)\end{vmatrix}.
> $$
> ([[Lec16.pdf#page=6|L16, sl. 6]])

> [!theorem] Lemma 4.5.1
> $$
> \frac{d}{dt}\Delta(t)=\begin{vmatrix}\dot a_{11}(t)&\dots&\dot a_{1n}(t)\\ \dots&\dots&\dots\\ a_{n1}(t)&\dots&a_{nn}(t)\end{vmatrix}+\dots+\begin{vmatrix}a_{11}(t)&\dots&a_{1n}(t)\\ \dots&\dots&\dots\\ \dot a_{n1}(t)&\dots&\dot a_{nn}(t)\end{vmatrix}
> $$
> ([[Lec16.pdf#page=6|L16, sl. 6]])

^thm

> [!proof]- Proof (board)
> $$
> \Delta(t)=\sum_{i_1\dots i_n}(-1)^{\sigma(i_1\dots i_n)}a_{1i_1}a_{2i_2}\dots a_{ni_n},
> $$
> here $\sigma$ is the parity of the permutation. Then
> $$
> \dot\Delta(t)=\sum_{i_1\dots i_n}(-1)^{\sigma(i_1\dots i_n)}\bigl[\dot a_{1i_1}a_{2i_2}\dots a_{ni_n}+a_{1i_1}\dot a_{2i_2}\dots a_{ni_n}+\dots+a_{1i_1}a_{2i_2}\dots\dot a_{ni_n}\bigr].\ ∎
> $$
> ([[Lec16.pdf#page=7|L16, sl. 7]])

^proof

> [!gap] The last step is not written out
> The board does not say explicitly that the $k$-th group of terms in the brackets is the expansion of the determinant with the $k$-th row differentiated.
