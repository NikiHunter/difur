---
id: symmetric-form-inverse
type: theorem
aliases: [Theorem 1.2.2]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=12]]", "[[Lec02-en#^s12]]", "[[Lec02.pdf#page=13]]", "[[Lec02-en#^s13]]", "[[Lec02.pdf#page=14]]", "[[Lec02-en#^s14]]"]
prereqs: ["[[Cauchy problem for an equation in symmetric form]]"]
used_in: []
status: verified
---
# Inverse function theorem for equations in symmetric form

> [!theorem] Theorem 1.2.2
> Let $m,n\in C(G)$, let $(x_0,y_0)\in G$ and let
> $$
> m(x_0,y_0)\cdot n(x_0,y_0)\neq0.
> $$
> Suppose also that $y=\varphi(x)$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$ for equation (1.2.2).
>
> Then $x=\varphi^{-1}(y)$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$ for equation (1.2.3) on some interval containing $y_0$. ([[Lec02.pdf#page=12|L2, sl. 12]])

^thm

> [!proof]- Proof (boards)
> $m,n\in C(G)$, $m(x_0,y_0)\cdot n(x_0,y_0)\neq0$ $\Rightarrow$ (the sign-preservation theorem for a continuous function) $\exists\,U(x_0,y_0)\subset G$: $m(x,y)\cdot n(x,y)\neq0$ $\forall(x,y)\in U(x_0,y_0)$.
>
> By assumption $\varphi$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$ for (1.2.2) $\Rightarrow$
> $$
> \begin{cases}\varphi\ \text{is defined on}\ (a,b)\ni x_0,\\ \exists\,\varphi'\ \text{on}\ (a,b),\\ \dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))},\\ \varphi(x_0)=y_0.\end{cases}
> $$
> ([[Lec02.pdf#page=13|L2, sl. 13]])
>
> $m(x,y)\cdot n(x,y)\neq0$ $\forall(x,y)\in U(x_0,y_0)$ $\Rightarrow$ $-\dfrac{m(x,y)}{n(x,y)}\neq0$ $\forall(x,y)\in U(x_0,y_0)$
> $\Rightarrow$ $\varphi'=\dfrac{d\varphi}{dx}=-\dfrac{m(x,y)}{n(x,y)}\neq0$ on some interval $(a,b)\ni x_0$; $\varphi'\in C([a,b])$
> $\Rightarrow$ $\varphi$ is strictly monotone on $(a,b)\ni x_0$
> $\Rightarrow$ $\exists\,\varphi^{-1}=\varphi^{-1}(y)$ on $(\alpha,\beta)\ni y_0$ $\Rightarrow$ $\varphi^{-1}\in C([\alpha,\beta])$;
> $$
> \frac{d}{dy}\varphi^{-1}(y)=\frac{1}{\varphi'(x)}=\frac{1}{\varphi'(\varphi^{-1}(y))}=-\frac{n(\varphi^{-1}(y),y)}{m(\varphi^{-1}(y),y)};
> $$
> $\varphi(x_0)=\varphi(\varphi^{-1}(y_0))=y_0$ $\Rightarrow$ $x_0=\varphi^{-1}(y_0)$ ⟦T-L02P14⟧. ∎ ([[Lec02.pdf#page=14|L2, sl. 14]])

^proof

> [!warning] ⟦T-L02P14⟧ Slip of the pen on the board (fix adopted, marked)
> The last line of the board reads $x_0=\varphi^{-1}(x_0)$; by the previous equality $\varphi(\varphi^{-1}(y_0))=y_0$ it should be $x_0=\varphi^{-1}(y_0)$. ([[Lec02.pdf#page=14|L2, sl. 14]])

![[Lec02_с13_график.png]]
