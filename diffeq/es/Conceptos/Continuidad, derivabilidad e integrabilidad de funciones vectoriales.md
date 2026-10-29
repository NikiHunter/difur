---
id: vector-functions
type: definition
aliases: [definición 2.2.1, función vectorial, derivada de una función vectorial, integral de una función vectorial]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=13]]", "[[Lec06-es#^s13]]", "[[Lec08.pdf#page=5]]", "[[Lec08-es#^s5]]"]
prereqs: []
used_in: ["[[Forma vectorial de un sistema normal]]", "[[Lema de las ecuaciones integrales equivalentes para sistemas]]"]
status: verified
---
# Continuidad, derivabilidad e integrabilidad de funciones vectoriales

> [!definition] Definición 2.2.1
> Sea $x_i:\mathbb{R}\to\mathbb{R}$,
> $$
> x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix},\qquad
> \frac{dx}{dt}=\begin{pmatrix}\dfrac{dx_1}{dt}\\ \vdots\\ \dfrac{dx_m}{dt}\end{pmatrix},\qquad
> \int_a^bx(t)dt=\begin{pmatrix}\int_a^bx_1(t)dt\\ \vdots\\ \int_a^bx_m(t)dt\end{pmatrix}.
> $$
> $x(t)$ es continua si para $\forall i=1,\dots,m$ las funciones $x_i(t)$ son continuas. $x(t)$ es derivable si para $\forall i=1,\dots,m$ las funciones $x_i(t)$ son derivables. ([[Lec06.pdf#page=13|L6, diap. 13]])

^def

La integral por componentes de una función vectorial aparece también en el lema 2.4.1 (anotación manuscrita: $\int_{t_0}^tf\,ds=\Bigl(\int_{t_0}^tf_1ds,\dots,\int_{t_0}^tf_nds\Bigr)^T$). ([[Lec08.pdf#page=5|L8, diap. 5]])
