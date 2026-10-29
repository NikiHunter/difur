---
id: extension-criterion
type: theorem
aliases: [Theorem 2.6.1, conditions for extending a solution beyond a point]
tags: [ode/extension]
sources: ["[[Lec10.pdf#page=10]]", "[[Lec10-en#^s10]]", "[[Lec10.pdf#page=11]]", "[[Lec10-en#^s11]]", "[[Lec10.pdf#page=12]]", "[[Lec10-en#^s12]]", "[[Lec10.pdf#page=13]]", "[[Lec10-en#^s13]]", "[[Lec10.pdf#page=14]]", "[[Lec10-en#^s14]]"]
prereqs: ["[[Extension of a solution]]", "[[Picard's theorem]]", "[[Lemma on equivalent integral equations for systems]]"]
used_in: []
status: needs-check
---
# Necessary and sufficient conditions for extending a solution

> [!theorem] Theorem 2.6.1
> A solution $\varphi(t)$ on $(a,b)$ can be extended to the right beyond the point $b$ if and only if
> 1. $\exists\lim\limits_{t\to b-0}\varphi(t)=\beta$,
> 2. $(b,\beta)\in G$.
>
> ([[Lec10.pdf#page=10|L10, sl. 10]])

^thm

> [!proof]- Proof (boards)
> **(N) ($\Rightarrow$)** Let $\varphi$ be extendable to the right $\Rightarrow$ $\exists\,\psi$ a solution on $(a,b_1)$, $b_1>b$. $\psi\in C(a,b_1)$ since $\psi$ is a solution, and a solution is differentiable; $(t,\psi(t))\in G$ $\forall t\in(a,b_1)$ (sketch: $a<b<b_1$). Recall that a continuous function has a limit at an interior point:
> $$
> \exists\lim_{t\to b-0}\psi(t)=\psi(b)=\lim_{t\to b-0}\varphi(t),
> $$
> since $(t,\psi(t))\in G$ $\forall t\in(a,b)$ ⟦A-L10P11⟧ $\Rightarrow$ $(b,\psi(b))\in G$; $\beta=\psi(b)$.
>
> **(S) ($\Leftarrow$)** By [[Picard's theorem|Picard's theorem]] we can solve the Cauchy problem with initial data $(b,\beta)\in G$ ([[Lec10.pdf#page=11|L10, sl. 11]]) $\Rightarrow$ $\varphi_1(t)$ is a solution of the Cauchy problem with initial data $(b,\beta)$ on $(a,b_2)\ni b$ ⟦A-L10P12⟧. Consider
> $$
> \psi(t)=\begin{cases}\varphi(t),&t\in(a,b)\\ \varphi_1(t),&t\in[b,b_2)\end{cases}
> $$
> By our definition $\varphi\equiv\psi$ $\forall t\in(a,b)$. We have to show that $\psi$ is a solution of the system on $(a,b_2)$, i.e. we must check that $\psi\in C(a,b_2)$. $t\in(a,b)$, $t>t_0$: $\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds$. But on $(a,b)$ $\varphi\equiv\psi$! $\Rightarrow$ $\psi(t)=x_0+\int_{t_0}^tf(s,\psi(s))ds$ $\Rightarrow$ $\psi$ satisfies the integral equation. On the other hand, $\psi\in C(a,b_2)$, $f\in C(a,b_2)$ $\Rightarrow$ $f(s,\psi(s))\in C(a,b_2)$ $\Rightarrow$ $\int_{t_0}^tf(s,\psi(s))ds\in C(a,b_2)$. ([[Lec10.pdf#page=12|L10, sl. 12]])
>
> Pass to $\lim\limits_{t\to b}$: $\psi(b)=\beta=x_0+\int_{t_0}^bf(s,\psi(s))ds$. It remains to check $(b,b_2)$ ⟦T-L10P13⟧. On $(b,b_2)$ $\psi(t)\equiv\varphi_1(t)$, and $\varphi_1(t)$ is a solution of the Cauchy problem with initial data $(b,\beta)$:
> $$
> \psi(t)=\varphi_1(t)=\beta+\int_b^tf(s,\varphi_1(s))ds=x_0+\int_{t_0}^bf(s,\psi(s))ds+\int_b^tf(s,\psi(s))ds=x_0+\int_{t_0}^tf(s,\psi(s))ds
> $$
> $\Rightarrow$ $\psi$ is a solution. ∎ ([[Lec10.pdf#page=13|L10, sl. 13]])

^proof

> [!warning] ⟦A-L10P11⟧ The interval in the necessity part (open)
> On the board “$\forall t\in(a,b)$ $\Rightarrow(b,\psi(b))\in G$”; the point $b$ does not belong to $(a,b)$ — the conclusion follows from the line “$(t,\psi(t))\in G$ $\forall t\in(a,b_1)$” of the same board. ([[Lec10.pdf#page=11|L10, sl. 11]])

> [!warning] ⟦A-L10P12⟧ The interval for $\varphi_1$ and the continuity of $f$ (open)
> “$\varphi_1$ is a solution of the Cauchy problem with initial data $(b,\beta)$ on $(a,b_2)\ni b$”: Picard's theorem gives a solution only in a neighbourhood of the point $b$ (for example, on $(b-\delta,b_2)$); “$f\in C(a,b_2)$” is written instead of $f\in C(G)$. Written as on the board. ([[Lec10.pdf#page=12|L10, sl. 12]])

> [!warning] ⟦T-L10P13⟧ $(b,b_1)$ instead of $(b,b_2)$ (fix adopted, marked)
> On the board: “It remains to check $(b,b_1)$”, “On $(b,b_1)$”; the extension was built on $[b,b_2)$ on the previous board — $(b,b_2)$ is written above. ([[Lec10.pdf#page=13|L10, sl. 13]])

> [!tip] Remark (board): when a solution cannot be extended
> A solution cannot be extended if
> 1. $(b,\varphi(b))$ hits the boundary of the domain;
> 2. the limit $\lim\limits_{t\to b-0}\varphi(t)$ does not $\exists$ exist (figure: the curve oscillates faster and faster as it approaches $t=b$).
>
> ([[Lec10.pdf#page=14|L10, sl. 14]])

^remark

![[Lec10_s14_fig1.png]]

![[Lec10_s14_fig2.png]]
