---
id: lagrange-method
type: method
aliases: [variation of arbitrary constants, variation of constants for an ILDE-n, variation of parameters]
tags: [ode/linear-inhomogeneous]
sources: ["[[Lec14.pdf#page=3]]", "[[Lec14-en#^s3]]", "[[Lec14.pdf#page=5]]", "[[Lec14-en#^s5]]", "[[Lec14.pdf#page=7]]", "[[Lec14-en#^s7]]", "[[Lec14.pdf#page=9]]", "[[Lec14-en#^s9]]"]
prereqs: ["[[Inhomogeneous linear equation of order n]]", "[[Theorem justifying Lagrange's method]]", "[[Theorem on the general solution of an ILDE-n]]", "[[Wronskian]]"]
used_in: ["[[Example — Lagrange's method for n = 2]]"]
status: verified
---
# Lagrange's method

Applies to an [[Inhomogeneous linear equation of order n|inhomogeneous linear equation of order $n$]] (3.4.1) when an FSS $y_1,\dots,y_n$ of the corresponding homogeneous equation (3.4.2) is known. ([[Lec14.pdf#page=7|L14, sl. 7]])

> [!tip] Algorithm (by Theorems 3.4.2 and 3.4.1)
> 1. We look for a particular solution of the form $\psi=\alpha_1(t)y_1+\dots+\alpha_n(t)y_n$, where $\alpha_1',\dots,\alpha_n'$ satisfy the system of Theorem 3.4.2 (the first $n-1$ equations equal $0$, the last one $q$). ([[Lec14.pdf#page=7|L14, sl. 7]])
> 2. From the system we find $\alpha_i'(t)$ and integrate: $\alpha_i(t)=\int\alpha_i'(t)dt+C_i$ (this is done in the example for $n=2$). ([[Lec14.pdf#page=9|L14, sl. 9]])
> 3. By [[Theorem on the general solution of an ILDE-n|Theorem 3.4.1]] the general solution is $x(t)=\psi(t)+c_1y_1(t)+\dots+c_ny_n(t)$. ([[Lec14.pdf#page=5|L14, sl. 5]])

^algo

Example: [[Example — Lagrange's method for n = 2]].

> [!warning] ⟦A-L14P03⟧ “With constant coefficients” in the lecture goal (open)
> Lecture goal: “We will get acquainted with the method of variation of arbitrary constants for obtaining a solution of an inhomogeneous linear equation of order $n$ with constant coefficients”, but in (3.4.1) and in Theorem 3.4.2 the coefficients $p_i(t)$ are variable; the proof does not use constancy. ([[Lec14.pdf#page=3|L14, sl. 3]])

> [!gap] The solvability of the system for $\alpha_i'$ is not discussed on the slides
> The slides do not say why the system of Theorem 3.4.2 is solvable.

> [!external] Addition beyond the lecture material
> The determinant of the system for $\alpha_1',\dots,\alpha_n'$ is the Wronskian of the FSS $y_1,\dots,y_n$; it does not vanish ([[Theorem on properties of the Wronskian|Corollary 3.2.2]]), so the system is uniquely solvable for every $t$.
> Status: needs-check; this is not in the slides.
