---
id: integrating-factor-theorem
type: theorem
aliases: [Theorem 1.3.4, integrating factor μ(w)]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=16]]", "[[Lec03-en#^s16]]", "[[Lec03.pdf#page=17]]", "[[Lec03-en#^s17]]", "[[Lec03.pdf#page=18]]", "[[Lec03-en#^s18]]", "[[Lec03.pdf#page=19]]", "[[Lec03-en#^s19]]"]
prereqs: ["[[Integrating factor]]", "[[Criterion for an exact equation]]"]
used_in: ["[[Integrating factor method]]"]
status: verified
---
# Theorem on existence of an integrating factor

Consider a special case. Let the function $w\in C^1(G)$. ([[Lec03.pdf#page=16|L3, sl. 16]])

> [!theorem] Theorem 1.3.4
> There exists an integrating factor $\mu(w(x,y))$
> $$
> \Updownarrow
> $$
> the function
> $$
> \frac{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}
> $$
> depends only on $w$. ([[Lec03.pdf#page=16|L3, sl. 16]])

^thm

> [!proof]- Proof (boards)
> **(N)** Let $\exists\,\mu(w)$ be an integrating factor $\Rightarrow$ $\mu m\,dx+\mu n\,dy=0$ is an exact equation $\Rightarrow$ $\dfrac{\partial(\mu m)}{\partial y}=\dfrac{\partial(\mu n)}{\partial x}$ $\Rightarrow$
> $$
> \frac{\partial(\mu m)}{\partial y}=\frac{\partial\mu}{\partial y}m+\mu\frac{\partial m}{\partial y}=\frac{d\mu}{dw}\cdot\frac{\partial w}{\partial y}\cdot m+\mu\frac{\partial m}{\partial y},\qquad
> \frac{\partial(\mu n)}{\partial x}=\frac{\partial\mu}{\partial x}n+\mu\frac{\partial n}{\partial x}=\frac{d\mu}{dw}\cdot\frac{\partial w}{\partial x}\cdot n+\mu\frac{\partial n}{\partial x}
> $$
> (here $\mu=\mu(w)$, $w=w(x,y)$, $\dfrac{\partial}{\partial y}\mu(w)=\dfrac{d\mu}{dw}\cdot\dfrac{\partial w}{\partial y}$, $\dfrac{\partial}{\partial x}\mu(w)=\dfrac{d\mu}{dw}\cdot\dfrac{\partial w}{\partial x}$)
> $$
> \Rightarrow\ \frac{d\mu}{dw}\Bigl(m\frac{\partial w}{\partial y}-n\frac{\partial w}{\partial x}\Bigr)=\mu\Bigl(\frac{\partial n}{\partial x}-\frac{\partial m}{\partial y}\Bigr).
> $$
> ([[Lec03.pdf#page=17|L3, sl. 17]])
> $$
> \Rightarrow\ \underbrace{\frac1\mu\frac{d\mu}{dw}}_{\text{a function of }w}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}
> \ \Rightarrow\ \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}\ \text{is also a function of}\ w.
> $$
> **(S)** Let $\dfrac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}$ be a function that depends only on $w$ $\Rightarrow$ on the board: $\dfrac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}=:f(w)$ ⟦M-L03P18⟧. We claim that $\mu(w)=e^{\int f(w)dw}$.
>
> Check that $\mu(w)$ is an integrating factor: $\mu(w)\neq0$ (since we defined $\mu(w)=e^{\int f(w)dw}$) ✓. ([[Lec03.pdf#page=18|L3, sl. 18]])
>
> $\mu(w)\in C^1(G)$, since $m,n\in C^1(G)$, $w\in C^1(G)$ $\Rightarrow$ $f(w)\in C(G)$ $\Rightarrow$ $\mu(w)\in C^1(G)$ ✓.
>
> It only remains to check that $\dfrac{\partial(\mu m)}{\partial y}=\dfrac{\partial(\mu n)}{\partial x}$ $\iff$ $\dfrac{\partial\mu}{\partial y}m+\mu\dfrac{\partial m}{\partial y}=\dfrac{\partial\mu}{\partial x}n+\mu\dfrac{\partial n}{\partial x}$;
> $$
> \frac{\partial\mu}{\partial y}=\frac{d\mu}{dw}\cdot\frac{\partial w}{\partial y}=\mu(w)f(w)\cdot\frac{\partial w}{\partial y},\qquad
> \frac{d\mu}{dw}=\frac{d\bigl(e^{\int f(w)dw}\bigr)}{dw}=e^{\int f(w)dw}\cdot f(w)=\mu(w)\cdot f(w)
> $$
> $$
> \Rightarrow\ \mu(w)f(w)\frac{\partial w}{\partial y}m+\mu(w)\frac{\partial m}{\partial y}=\mu(w)f(w)\frac{\partial w}{\partial x}n+\mu(w)\frac{\partial n}{\partial x}
> $$
> (the factor $\mu(w)$ is crossed out on the board)
> $$
> f(w)\Bigl[m\frac{\partial w}{\partial y}-n\frac{\partial w}{\partial x}\Bigr]=\frac{\partial n}{\partial x}-\frac{\partial m}{\partial y}
> \ \Rightarrow\ f(w)=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}\ ✓ \ ∎
> $$
> ([[Lec03.pdf#page=19|L3, sl. 19]])

^proof

> [!warning] ⟦M-L03P18⟧ In the sufficiency part $f(w)$ is defined by an “upside-down” fraction (fix adopted, marked)
> On the board $f(w)$ is defined as $\dfrac{m w_y-n w_x}{n_x-m_y}$ (the function from the statement), while the check at the end of the proof needs $f(w)=\dfrac{n_x-m_y}{m w_y-n w_x}$ — the reciprocal fraction. The same expression is obtained in the necessity part ($\frac1\mu\frac{d\mu}{dw}$) and used in the special cases. **Fix:** in (S) set $f(w):=\dfrac{\partial n/\partial x-\partial m/\partial y}{m\,\partial w/\partial y-n\,\partial w/\partial x}$ (it is a function of $w$ if the fraction from the statement depends on $w$); then $\mu(w)=e^{\int f(w)dw}$ and the check goes through. ([[Lec03.pdf#page=18|L3, sl. 18]], [[Lec03.pdf#page=19|sl. 19]])

> [!warning] ⟦U-L03P17⟧ Orientation of pages 17–20 and the part 1 transcription
> In part 1 boards 17–20 were marked as upside down and their content was reconstructed “from the meaning” (in the special cases with errors in the fractions). During the stage 2 check the pages rendered in normal orientation; the computations above were rewritten from the image. See [[Issues register]]. ([[Lec03.pdf#page=17|L3, sl. 17]])
