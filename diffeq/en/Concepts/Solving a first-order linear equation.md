---
id: linear-first-order-method
type: method
aliases: [substitution y = u·v, derivation of the formula for the linear equation]
tags: [ode/first-order-methods]
sources: ["[[Lec04.pdf#page=5]]", "[[Lec04-en#^s5]]", "[[Lec04.pdf#page=6]]", "[[Lec04-en#^s6]]"]
prereqs: ["[[First-order linear equation]]", "[[Separation of variables]]"]
used_in: []
status: verified
---
# Solving a first-order linear equation

Applies to a [[First-order linear equation|linear equation]] $y'=p(x)y+q(x)$. On the boards the general-solution formula is derived by the substitution $y=u\cdot v$ (the boards do not name the method). ([[Lec04.pdf#page=5|L4, sl. 5]])

> [!tip] Algorithm (boards)
> 1. $y'=p(x)y+q(x)$; set $y(x)=u(x)\cdot v(x)$:
> $$
> u'\cdot v+v'\cdot u=p(x)uv+q(x)\quad\Rightarrow\quad u'v+u\,(v'-p\cdot v)=q.
> $$
> 2. Choose $v$ so that $v'-pv=0$:
> $$
> v'-pv=\frac{dv}{dx}-p\cdot v=0\ \Rightarrow\ \frac{dv}{v}=p(x)dx\ \Rightarrow\ \ln|v|=\int p(x)dx+C\qquad(*)
> $$
> We need at least one such function $v$. Therefore we set $C=0$ in $(*)$ $\Rightarrow$ $\boxed{v(x)=e^{\int p(x)dx}}$ $\Rightarrow$ $u'\cdot v=q(x)$, and the function $v$ is known to us. ([[Lec04.pdf#page=5|L4, sl. 5]])
> 3. $\dfrac{du}{dx}\cdot v=q(x)$ $\Rightarrow$ $du=v^{-1}(x)\cdot q(x)dx$ $\Rightarrow$ $\boxed{u(x)=\displaystyle\int\frac{q(x)}{v(x)}dx+C}$.
> 4. Thus $y=u\cdot v$, $v(x)=e^{\int p(x)dx}$ $\Rightarrow$ $\dfrac{1}{v(x)}=e^{-\int p(x)dx}$, $u(x)=\displaystyle\int e^{-\int p(x)dx}\cdot q(x)dx+C$
> $$
> \Rightarrow\quad\boxed{y=e^{\int p(x)dx}\cdot\Bigl[C+\int e^{-\int p(x)dx}\cdot q(x)dx\Bigr]}
> $$
> ([[Lec04.pdf#page=6|L4, sl. 6]])

^algo
