---
id: solution-extension
type: definition
aliases: [Definition 2.6.1, extendability of a solution, extendable to the right beyond b]
tags: [ode/extension]
sources: ["[[Lec10.pdf#page=9]]", "[[Lec10-en#^s9]]"]
prereqs: ["[[Solution of a normal system]]"]
used_in: ["[[Necessary and sufficient conditions for extending a solution]]", "[[Complete solution]]"]
status: verified
---
# Extension of a solution

Let a normal system $\dfrac{dx}{dt}=f(t,x)$, $G\subset\mathbb{R}^{n+1}_{t,x}$ be given such that $f\in C(G)$ and $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$. Let $\varphi(t)$ be a solution of the normal system on $(a,b)$. ([[Lec10.pdf#page=9|L10, sl. 9]])

> [!definition] Definition 2.6.1
> We say that a solution $\varphi(t)$ is **extendable to the right beyond the point $b$** if $\exists\,\psi(t)$ is a solution on an interval $(a,b_1)$, $b_1>b$, such that
> $$
> \varphi(t)=\psi(t)\qquad\forall t\in(a,b).
> $$
> The function $\psi(t)$ is called an **extension** of $\varphi(t)$ beyond the point $b$. ([[Lec10.pdf#page=9|L10, sl. 9]])

^def
