---
id: matrix-trace
type: definition
aliases: [Definition 4.5.1, "Sp P", "Tr P"]
tags: [ode/liouville]
sources: ["[[Lec16.pdf#page=4]]", "[[Lec16-en#^s4]]"]
prereqs: ["[[Homogeneous linear system]]"]
used_in: ["[[Ostrogradsky–Liouville formula]]"]
status: verified
---
# Trace of a matrix

We consider the homogeneous system (slide “§5. The Ostrogradsky–Liouville formula”):
$$
\frac{dx}{dt}=\mathbb{P}(t)x,\quad x\in\mathbb{R}^n,\quad\mathbb{P}(t)=\begin{pmatrix}p_{11}(t)&\dots&p_{1n}(t)\\ \dots&\dots&\dots\\ p_{n1}(t)&\dots&p_{nn}(t)\end{pmatrix},\quad\mathbb{P}(t)\in C(a,b);
$$
consider $n$ solutions of the system $\varphi_1(t),\dots,\varphi_n(t)$ and the determinant $W(t)=\det(\varphi_1(t)\ \dots\ \varphi_n(t))$. ([[Lec16.pdf#page=4|L16, sl. 4]])

> [!definition] Definition 4.5.1
> The **trace** of a matrix $\mathbb{P}(t)$ is
> $$
> \mathrm{Sp}\,\mathbb{P}(t)=\mathrm{Tr}\,\mathbb{P}(t)=p_{11}(t)+\dots p_{nn}(t).
> $$
> ([[Lec16.pdf#page=4|L16, sl. 4]])

^def

> [!warning] ⟦S-L16P04⟧ The chapter in the header of slides 4–7 (fix adopted, marked)
> The header reads “Ch. 3. Linear DEs of higher orders”, but the numbering (4.5.x) and the content (systems) belong to Chapter 4 “Linear systems of DEs”; in the notes §5 is assigned to Chapter 4. ([[Lec16.pdf#page=4|L16, sl. 4]])
