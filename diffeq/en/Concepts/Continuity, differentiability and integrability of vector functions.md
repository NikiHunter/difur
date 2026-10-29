---
id: vector-functions
type: definition
aliases: [Definition 2.2.1, vector function, derivative of a vector function, integral of a vector function]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=13]]", "[[Lec06-en#^s13]]", "[[Lec08.pdf#page=5]]", "[[Lec08-en#^s5]]"]
prereqs: []
used_in: ["[[Vector form of a normal system]]", "[[Lemma on equivalent integral equations for systems]]"]
status: verified
---
# Continuity, differentiability and integrability of vector functions

> [!definition] Definition 2.2.1
> Let $x_i:\mathbb{R}\to\mathbb{R}$,
> $$
> x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix},\qquad
> \frac{dx}{dt}=\begin{pmatrix}\dfrac{dx_1}{dt}\\ \vdots\\ \dfrac{dx_m}{dt}\end{pmatrix},\qquad
> \int_a^bx(t)dt=\begin{pmatrix}\int_a^bx_1(t)dt\\ \vdots\\ \int_a^bx_m(t)dt\end{pmatrix}.
> $$
> $x(t)$ is continuous if for $\forall i=1,\dots,m$ the functions $x_i(t)$ are continuous. $x(t)$ is differentiable if for $\forall i=1,\dots,m$ the functions $x_i(t)$ are differentiable. ([[Lec06.pdf#page=13|L6, sl. 13]])

^def

The componentwise integral of a vector function is also written in Lemma 2.4.1 (handwritten note: $\int_{t_0}^tf\,ds=\Bigl(\int_{t_0}^tf_1ds,\dots,\int_{t_0}^tf_nds\Bigr)^T$). ([[Lec08.pdf#page=5|L8, sl. 5]])
