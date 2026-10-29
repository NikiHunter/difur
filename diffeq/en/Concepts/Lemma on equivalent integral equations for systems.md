---
id: equivalent-integral-equations-systems
type: lemma
aliases: [Lemma 2.4.1]
tags: [ode/picard]
sources: ["[[Lec08.pdf#page=5]]", "[[Lec08-en#^s5]]"]
prereqs: ["[[Cauchy problem for a normal system]]", "[[Lemma on the equivalent integral equation]]", "[[Continuity, differentiability and integrability of vector functions]]"]
used_in: ["[[Necessary and sufficient conditions for extending a solution]]", "[[Picard iterates]]", "[[Picard's theorem]]", "[[Uniqueness theorem]]"]
status: verified
---
# Lemma on equivalent integral equations for systems

> [!theorem] Lemma 2.4.1 (on equivalent integral equations)
> $\varphi(t)$ is a solution of the Cauchy problem for the normal system $\dfrac{dx}{dt}=f(t,x)$ with initial data $(t_0,x_0)$
> $$
> \Leftrightarrow
> $$
> $\varphi(t)$ is a solution of the integral equation
> $$
> \varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds.
> $$
> Handwritten note: $f(t,x_1,\dots,x_n)=(f_1,\dots,f_n)^T$, $\int_{t_0}^tf\,ds=\bigl(\int_{t_0}^tf_1ds,\dots,\int_{t_0}^tf_nds\bigr)^T$. ([[Lec08.pdf#page=5|L8, sl. 5]])

^thm

> [!gap] The proof of Lemma 2.4.1 is not given on the slides
> For a scalar equation the same statement is proved in [[Lemma on the equivalent integral equation|Lemma 1.4.1]]; the slides give no separate proof for systems.
