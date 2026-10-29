---
id: wronskian
type: definition
aliases: [Wronski determinant, Definition 3.2.1, "W(t)"]
tags: [ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=7]]", "[[Lec12-en#^s7]]"]
prereqs: ["[[Homogeneous linear equation of order n]]"]
used_in: ["[[Lagrange's method]]", "[[Real fundamental system of solutions]]", "[[Determinant of solutions of a homogeneous linear system]]", "[[Example — Lagrange's method for n = 2]]", "[[Theorem on properties of the Wronskian]]", "[[Ostrogradsky–Liouville formula]]"]
status: verified
---
# Wronskian

Consider $n$ solutions of the HLDE-$n$ $x_1(t),\dots,x_n(t)$. ([[Lec12.pdf#page=7|L12, sl. 7]])

> [!definition] Definition 3.2.1
> The scalar function
> $$
> \mathcal{W}(t):=\begin{vmatrix}x_1(t)&\dots&x_n(t)\\ x_1'(t)&\dots&x_n'(t)\\ \vdots&\vdots&\vdots\\ x_1^{(n-1)}(t)&\dots&x_n^{(n-1)}(t)\end{vmatrix}
> $$
> is called the **Wronski determinant** or **Wronskian** of our system of equations. ([[Lec12.pdf#page=7|L12, sl. 7]])

^def

For $n=2$ (used in the example for Lagrange's method): $\mathcal W=\begin{vmatrix}x_1&x_2\\ x_1'&x_2'\end{vmatrix}=x_1x_2'-x_2x_1'$ — Definition 3.2.1 written out. ([[Lec12.pdf#page=7|L12, sl. 7]])
