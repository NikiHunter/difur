---
id: normal-system-vector-form
type: definition
aliases: ["dx/dt = f(t,x)", vector form of the normal system]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=10]]", "[[Lec06-en#^s10]]", "[[Lec06.pdf#page=14]]", "[[Lec06-en#^s14]]"]
prereqs: ["[[Normal system]]", "[[Continuity, differentiability and integrability of vector functions]]"]
used_in: ["[[Linear system of ODEs]]", "[[Solution of a normal system]]"]
status: verified
---
# Vector form of a normal system

> [!definition] Vector form (slide)
> Let $G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}$ and let $f_i:G\to\mathbb{R}$, $i=1,\dots,m$. Consider the normal system
> $$
> \begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m)\\ \qquad\vdots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m)\end{cases}
> $$
> and the vector functions $x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix}\in\mathbb{R}^m$ and $f=\begin{pmatrix}f_1\\ \vdots\\ f_m\end{pmatrix}:G\to\mathbb{R}^m$. Then
> $$
> \boxed{\frac{dx}{dt}=f(t,x)}
> $$
> is the vector form of the normal system. ([[Lec06.pdf#page=14|L6, sl. 14]])

^def

Vectors: $x=\begin{pmatrix}x_1\\ \vdots\\ x_m\end{pmatrix}\in\mathbb{R}^m$ (beginning of §2 “Vector form of a normal system”; norms — [[Vector norms]], [[Matrix norm]]). ([[Lec06.pdf#page=10|L6, sl. 10]])
