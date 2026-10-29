---
id: linear-first-order-method
type: method
aliases: [sustitución y = u·v, deducción de la fórmula de la ecuación lineal]
tags: [ode/first-order-methods]
sources: ["[[Lec04.pdf#page=5]]", "[[Lec04-es#^s5]]", "[[Lec04.pdf#page=6]]", "[[Lec04-es#^s6]]"]
prereqs: ["[[Ecuación lineal de primer orden]]", "[[Separación de variables]]"]
used_in: []
status: verified
---
# Resolución de la ecuación lineal de primer orden

Se aplica a una [[Ecuación lineal de primer orden|ecuación lineal]] $y'=p(x)y+q(x)$. En las pizarras la fórmula de la solución general se deduce con la sustitución $y=u\cdot v$ (las pizarras no dan nombre al método). ([[Lec04.pdf#page=5|L4, diap. 5]])

> [!tip] Algoritmo (pizarras)
> 1. $y'=p(x)y+q(x)$; hagamos $y(x)=u(x)\cdot v(x)$:
> $$
> u'\cdot v+v'\cdot u=p(x)uv+q(x)\quad\Rightarrow\quad u'v+u\,(v'-p\cdot v)=q.
> $$
> 2. Elegimos $v$ de modo que $v'-pv=0$:
> $$
> v'-pv=\frac{dv}{dx}-p\cdot v=0\ \Rightarrow\ \frac{dv}{v}=p(x)dx\ \Rightarrow\ \ln|v|=\int p(x)dx+C\qquad(*)
> $$
> Nos basta con una función $v$ así. Por eso hacemos $C=0$ en $(*)$ $\Rightarrow$ $\boxed{v(x)=e^{\int p(x)dx}}$ $\Rightarrow$ $u'\cdot v=q(x)$, y la función $v$ ya la conocemos. ([[Lec04.pdf#page=5|L4, diap. 5]])
> 3. $\dfrac{du}{dx}\cdot v=q(x)$ $\Rightarrow$ $du=v^{-1}(x)\cdot q(x)dx$ $\Rightarrow$ $\boxed{u(x)=\displaystyle\int\frac{q(x)}{v(x)}dx+C}$.
> 4. Así, $y=u\cdot v$, $v(x)=e^{\int p(x)dx}$ $\Rightarrow$ $\dfrac{1}{v(x)}=e^{-\int p(x)dx}$, $u(x)=\displaystyle\int e^{-\int p(x)dx}\cdot q(x)dx+C$
> $$
> \Rightarrow\quad\boxed{y=e^{\int p(x)dx}\cdot\Bigl[C+\int e^{-\int p(x)dx}\cdot q(x)dx\Bigr]}
> $$
> ([[Lec04.pdf#page=6|L4, diap. 6]])

^algo
