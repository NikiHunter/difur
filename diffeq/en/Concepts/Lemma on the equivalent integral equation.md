---
id: equivalent-integral-equation-lemma
type: lemma
aliases: [Lemma 1.4.1, equivalent integral equation]
tags: [ode/peano]
sources: ["[[Lec04.pdf#page=7]]", "[[Lec04-en#^s7]]", "[[Lec04.pdf#page=9]]", "[[Lec04-en#^s9]]", "[[Lec04.pdf#page=10]]", "[[Lec04-en#^s10]]", "[[Lec04.pdf#page=11]]", "[[Lec04-en#^s11]]", "[[Lec05.pdf#page=5]]", "[[Lec05-en#^s5]]"]
prereqs: ["[[Solution of the integral equation]]", "[[Cauchy problem]]"]
used_in: ["[[Lemma on equivalent integral equations for systems]]", "[[Peano's theorem]]"]
status: verified
---
# Lemma on the equivalent integral equation

The equation $\dfrac{dx}{dt}=f(t,x)$, $f\in C(G)$, $G\subset\mathbb{R}^2_{t,x}$ (1.4.1). ([[Lec04.pdf#page=7|L4, sl. 7]])

> [!theorem] Lemma 1.4.1 (on the equivalent integral equation)
> $\varphi(t)$ is a solution of the Cauchy problem for equation (1.4.1) with initial data $(t_0,x_0)$
> $$
> \Leftrightarrow
> $$
> $\varphi(t)$ is a solution of the integral equation (1.4.2). ([[Lec04.pdf#page=9|L4, sl. 9]])

^thm

> [!proof]- Proof (boards)
> **(N)** $\varphi(t)$ is a solution of the equation $\dfrac{dx}{dt}=f(t,x)$ on $(a,b)$ $\Rightarrow$
> 1. $\exists\,\varphi'$ $\forall t\in(a,b)$;
> 2. $(t,\varphi(t))\in G$ $\forall t\in(a,b)$;
> 3. $\varphi'(t)=f(t,\varphi(t))$ $\forall t\in(a,b)$
> $$
> \Downarrow\qquad\underbrace{\int_{t_0}^{t}\varphi'(s)ds}_{\varphi(t)-\varphi(t_0)}=\int_{t_0}^{t}f(s,\varphi(s))ds\ \Rightarrow\ \varphi(t)=\varphi(t_0)+\int_{t_0}^{t}f(s,\varphi(s))ds.
> $$
> ([[Lec04.pdf#page=10|L4, sl. 10]])
>
> **(S)** $\varphi(t)$ is a solution of the integral equation $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds$ $\Downarrow$
> 1. $f\in C(G)$ $\Rightarrow$ $\varphi\in C^1(G)$ $\Rightarrow$ $\exists\,\varphi'$ ⟦F-L04P11⟧;
> 2. $(t,\varphi(t))\in G$;
> 3. $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds\ \Big|\ \dfrac{d}{dt}$ $\Rightarrow$ $\varphi'(t)=f(t,\varphi(t))$. ∎
>
> ([[Lec04.pdf#page=11|L4, sl. 11]])

^proof

> [!warning] ⟦F-L04P11⟧ Smoothness class in item 1
> The board clearly shows $\varphi\in C^1(G)$ (it reads so in the image). Since $\varphi$ is a function of $t$, smoothness on the interval $(a,b)$ is meant. Written as on the board. ([[Lec04.pdf#page=11|L4, sl. 11]])

The lemma reduces [[Peano's theorem|Peano's theorem]] to the existence of a solution of the integral equation. ([[Lec05.pdf#page=5|L5, sl. 5]])
