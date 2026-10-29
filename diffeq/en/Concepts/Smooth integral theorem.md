---
id: smooth-integral-theorem
type: theorem
aliases: [Theorem 1.2.4]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=20]]", "[[Lec02-en#^s20]]", "[[Lec02.pdf#page=21]]", "[[Lec02-en#^s21]]", "[[Lec02.pdf#page=22]]", "[[Lec02-en#^s22]]", "[[Lec02.pdf#page=23]]", "[[Lec02-en#^s23]]"]
prereqs: ["[[Integral of an equation in symmetric form]]", "[[Singular point of an equation in symmetric form]]", "[[Cauchy problem for an equation in symmetric form]]"]
used_in: []
status: verified
---
# Smooth integral theorem

> [!theorem] Theorem 1.2.4
> Let $u$ be a smooth integral of equation (1.2.1), and let $(x_0,y_0)\in G$ be a non-singular point.
>
> Then the equation
> $$
> u(x,y)=u(x_0,y_0)
> $$
> is solvable and its solution
> - either can be written as $y=\varphi(x)$, where $\varphi$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$ for equation (1.2.2);
> - or can be written as $x=\psi(y)$, where $\psi$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$ for equation (1.2.3).
>
> ([[Lec02.pdf#page=20|L2, sl. 20]])

^thm

> [!proof]- Proof (boards)
> Let (to be definite) $\dfrac{\partial u}{\partial y}(x_0,y_0)\neq0$. Consider $F(x,y)=u(x,y)-u(x_0,y_0)$.
>
> **Implicit function theorem.** (1) $F\in C^1(V(x_0,y_0))$, (2) $F(x_0,y_0)=0$, (3) $\dfrac{\partial F}{\partial y}(x_0,y_0)\neq0$ $\Rightarrow$ $\exists$ a unique $\varphi(x)$: $\varphi\in C^1([a,b])$, $(a,b)\ni x_0$, $\varphi(x_0)=y_0$, $F(x,\varphi(x))=0$. ⟦T-L02P21⟧
>
> We check properties (1)–(3) for our function $F$: $u$ is a smooth integral $\Rightarrow$ $u\in C^1(G)$ $\Rightarrow$ $F(x,y)\in C^1(V(x_0,y_0))$ $\Rightarrow$ (1) ✓; $F(x_0,y_0)=u(x_0,y_0)-u(x_0,y_0)=0$ $\Rightarrow$ (2) ✓; $\dfrac{\partial F}{\partial y}(x_0,y_0)=\dfrac{\partial u}{\partial y}(x_0,y_0)\neq0$ $\Rightarrow$ (3) ✓. ([[Lec02.pdf#page=21|L2, sl. 21]])
>
> $\Rightarrow$ $\exists\,\varphi(x)$: $\varphi(x_0)=y_0$, $\varphi\in C^1([a,b])$, $(a,b)\ni x_0$.
> $$
> u(x,\varphi(x))-u(x_0,y_0)=0\ \Big|\ \frac{d}{dx}
> \qquad\Rightarrow\qquad
> \frac{\partial u}{\partial x}(x,\varphi(x))+\frac{\partial u}{\partial y}(x,\varphi(x))\cdot\frac{d\varphi}{dx}=0.
> $$
> We have to check that $\dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))}$.
>
> $u$ is an integral $\Rightarrow$ $\begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}=\dfrac{\partial u}{\partial x}n-\dfrac{\partial u}{\partial y}m\equiv0$. ([[Lec02.pdf#page=22|L2, sl. 22]])
>
> $$
> \begin{cases}\dfrac{\partial u}{\partial x}(x,\varphi(x))+\dfrac{\partial u}{\partial y}(x,\varphi(x))\dfrac{d\varphi}{dx}=0\\[2mm] \dfrac{\partial u}{\partial x}n=\dfrac{\partial u}{\partial y}m\end{cases}
> \ \Downarrow\ \
> \frac{\partial u}{\partial x}=\frac{\partial u}{\partial y}\cdot\frac{m}{n}
> $$
> (the sign in this line is corrected — ⟦T-L02P23⟧)
> $$
> \frac{\partial u}{\partial y}\cdot\frac mn+\frac{\partial u}{\partial y}\cdot\frac{d\varphi}{dx}=0
> \ \Rightarrow\ \underbrace{\frac{\partial u}{\partial y}}_{\neq0}\left(\frac mn+\frac{d\varphi}{dx}\right)=0
> \ \Rightarrow\ \frac{d\varphi}{dx}+\frac{m(x,\varphi(x))}{n(x,\varphi(x))}=0
> \ \Rightarrow\ \frac{d\varphi}{dx}=-\frac{m(x,\varphi(x))}{n(x,\varphi(x))}. \ ∎
> $$
> ([[Lec02.pdf#page=23|L2, sl. 23]])

^proof

> [!warning] ⟦T-L02P21⟧ Slip in the hypothesis of the implicit function theorem (fix adopted, marked)
> On the board condition (3) is written as $\dfrac{\partial F}{\partial y}(x_0,y_0)=0$; on the same board, when condition (3) is checked, one gets $\dfrac{\partial F}{\partial y}(x_0,y_0)=\dfrac{\partial u}{\partial y}(x_0,y_0)\neq0$ — the condition must be “$\neq0$”. ([[Lec02.pdf#page=21|L2, sl. 21]])

> [!warning] ⟦T-L02P23⟧ A superfluous minus on the board (fix adopted, marked)
> On the board: $\dfrac{\partial u}{\partial x}=-\dfrac{\partial u}{\partial y}\cdot\dfrac mn$. From $\dfrac{\partial u}{\partial x}n=\dfrac{\partial u}{\partial y}m$ it follows that $\dfrac{\partial u}{\partial x}=\dfrac{\partial u}{\partial y}\cdot\dfrac mn$ without the minus; this is the version substituted in the next line of the same board. ([[Lec02.pdf#page=23|L2, sl. 23]])

> [!warning] ⟦U-L02P23⟧ Page orientation and the part 1 transcription
> The part 1 transcription marked pages 22–23 as upside down and reconstructed the proof “from the meaning” (with errors). During the stage 2 check both pages rendered in normal orientation; the computation above was rewritten from the image. See [[Issues register]]. ([[Lec02.pdf#page=23|L2, sl. 23]])
