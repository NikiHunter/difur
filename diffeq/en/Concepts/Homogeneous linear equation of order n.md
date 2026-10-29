---
id: homogeneous-linear-ode-n
type: definition
aliases: [HLDE-n, operator L, homogeneous LDE-n, ОЛДУ-n, ОДЛУ-n, ЛОДУ-n]
tags: [ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=4]]", "[[Lec12-en#^s4]]", "[[Lec12.pdf#page=5]]", "[[Lec12-en#^s5]]", "[[Lec14.pdf#page=4]]", "[[Lec14-en#^s4]]"]
prereqs: ["[[Linear ODE of order n]]"]
used_in: ["[[Inhomogeneous linear equation of order n]]", "[[Homogeneous linear equation with constant coefficients]]", "[[Wronskian]]", "[[Theorem on the linearity of the operator L]]", "[[Fundamental system of solutions]]"]
status: verified
---
# Homogeneous linear equation of order n

> [!definition] HLDE-$n$ and the operator $L$ (slide “§2. Homogeneous linear equation of order $n$”)
> $$
> x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0,\qquad p_1,\dots,p_n\in C((a,b)).
> $$
> Consider the operator $L:C^n((a,b))\to C((a,b))$,
> $$
> L(x):=x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x,\qquad x\in C^n((a,b));
> $$
> $$
> x(t)\ \text{is a solution of the HLDE-}n\ \Leftrightarrow\ L(x(t))\equiv0.
> $$
> ([[Lec12.pdf#page=4|L12, sl. 4]])

^def

> [!warning] ⟦S-L12P05⟧ Three abbreviations (fix adopted: the notes use “HLDE-$n$”)
> The slides call the same equation “ОЛДУ-$n$”, “ОДЛУ-$n$” ([[Lec12.pdf#page=5|L12, sl. 5]]) and “ЛОДУ-$n$” ([[Lec14.pdf#page=4|L14, sl. 4]]). The notes themselves use one abbreviation (here “HLDE-$n$”); quotations from the slides are left as they are. ([[Lec12.pdf#page=4|L12, sl. 4]])

> [!warning] ⟦S-L12P04⟧ Header of slides 4–8
> The subsection title in the header overlaps the edge, only “(ОЛДУ-$n$)” is visible; the title of slide 4 is “§2. Homogeneous linear equation of order $n$”. That title is used here. ([[Lec12.pdf#page=4|L12, sl. 4]])
