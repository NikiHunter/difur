---
id: order-m-to-system
type: theorem
aliases: [Proposition 2.1.1, relation between a DE of order m and a normal system]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=7]]", "[[Lec06-en#^s7]]", "[[Lec06.pdf#page=8]]", "[[Lec06-en#^s8]]"]
prereqs: ["[[ODE of order m]]", "[[Normal system]]", "[[Solution of a normal system]]"]
used_in: ["[[Existence and uniqueness theorem for LDE-n]]"]
status: verified
---
# Reducing an ODE of order m to a normal system

> [!theorem] Proposition 2.1.1
> Every DE of order $m$ reduces to a normal system of DEs of a special form. ([[Lec06.pdf#page=7|L6, sl. 7]])

^thm

> [!proof]- Proof (board)
> Consider the normal system of DEs of the following form:
> $$
> \begin{cases}\dfrac{dy_1}{dt}=y_2\\ \dfrac{dy_2}{dt}=y_3\\ \dots\dots\dots\\ \dfrac{dy_{m-1}}{dt}=y_m\\ \dfrac{dy_m}{dt}=f(t,y_1,y_2,\dots,y_m)\end{cases}
> \quad\Longleftrightarrow\quad
> \frac{d^mx}{dt^m}=f\Bigl(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}}\Bigr)
> $$
> (in the last equation the board has $f(t,y_1,y_2,\dots,y_{m-1})$ ⟦T-L06P08⟧).
>
> Let $x(t)$ be a solution of the DE of order $m$ $\Downarrow$
> $$
> \begin{cases}y_1(t)=x(t)\\ y_2(t)=\dfrac{dx}{dt}\\ \dots\dots\dots\\ y_m(t)=\dfrac{d^{m-1}x}{dt^{m-1}}\end{cases}
> $$
> — a solution of the system. ∎ ([[Lec06.pdf#page=8|L6, sl. 8]])

^proof

> [!warning] ⟦T-L06P08⟧ The last argument in the last equation of the system (fix adopted, marked)
> On the board: $\dfrac{dy_m}{dt}=f(t,y_1,y_2,\dots,y_{m-1})$. For $y_1=x,\dots,y_m=\dfrac{d^{m-1}x}{dt^{m-1}}$ the right-hand side of the equation of order $m$ depends on $y_1,\dots,y_m$ — it should be $f(t,y_1,\dots,y_m)$. ([[Lec06.pdf#page=8|L6, sl. 8]])
