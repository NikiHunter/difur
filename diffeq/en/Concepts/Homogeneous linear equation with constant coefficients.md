---
id: constant-coefficient-equation
type: definition
aliases: [HLDE-n with constant coefficients, "L(x) = x^(n) + a1 x^(n-1) + ... + an x"]
tags: [ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=3]]", "[[Lec13-en#^s3]]", "[[Lec13.pdf#page=8]]", "[[Lec13-en#^s8]]", "[[Lec13.pdf#page=15]]", "[[Lec13-en#^s15]]", "[[Lec13.pdf#page=16]]", "[[Lec13-en#^s16]]"]
prereqs: ["[[Homogeneous linear equation of order n]]"]
used_in: ["[[Euler's method]]", "[[Characteristic polynomial]]"]
status: needs-check
---
# Homogeneous linear equation with constant coefficients

> [!definition] The equation of §3 “Euler's method”
> $$
> L(x):=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx,\qquad L(x)=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx=0.
> $$
> ([[Lec13.pdf#page=8|L13, sl. 8]], [[Lec13.pdf#page=15|sl. 15]])

^def

Lecture goal: “We give a number of statements justifying Euler's method for solving a homogeneous linear equation of order $n$ with constant coefficients”. ([[Lec13.pdf#page=3|L13, sl. 3]])

> [!warning] ⟦A-L13P08⟧ The slides of §3 do not state that the coefficients are constant (open)
> In the formulas of slide 8 the coefficients are denoted $a_1,\dots,a_n$ (not $p_i(t)$), but that they are constant is said only in the lecture goal. Besides, in Lemma 3.3.2 the root is denoted $\lambda_0$ and in the functions $\lambda$. ([[Lec13.pdf#page=8|L13, sl. 8]])

Solved by [[Euler's method|Euler's method]] via the [[Characteristic polynomial|characteristic polynomial]]. ([[Lec13.pdf#page=16|L13, sl. 16]])
