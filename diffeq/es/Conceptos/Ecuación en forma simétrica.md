---
id: symmetric-form
type: definition
aliases: [ED en forma simétrica, ecuación (1.2.1), "m dx + n dy = 0"]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=6]]", "[[Lec02-es#^s6]]", "[[Lec02.pdf#page=7]]", "[[Lec02-es#^s7]]", "[[Lec02.pdf#page=8]]", "[[Lec02-es#^s8]]"]
prereqs: ["[[EDO de primer orden resuelta respecto a la derivada]]"]
used_in: ["[[Integral de una ecuación en forma simétrica]]", "[[Método del factor integrante]]", "[[Punto singular de una ecuación en forma simétrica]]", "[[Problema de Cauchy para una ecuación en forma simétrica]]", "[[Ecuación exacta]]", "[[Ecuación de variables separables]]", "[[Ecuación con variables separadas]]"]
status: verified
---
# Ecuación en forma simétrica

> [!definition] Definición 1.2.1
> Sea dado un dominio $G\subset\mathbb{R}^2$. Consideremos $m,n:G\to\mathbb{R}$. La ecuación
> $$
> m(x,y)dx+n(x,y)dy=0 \qquad (1.2.1)
> $$
> se llama **ED en forma simétrica**. ([[Lec02.pdf#page=6|L2, diap. 6]])

^def

Relación manuscrita con la ecuación resuelta respecto a la derivada: $y'=f(x,y)=\dfrac{dy}{dx}$, $dy-f(x,y)dx=0$. ([[Lec02.pdf#page=6|L2, diap. 6]])

> [!tip] Dos ecuaciones en lugar de una (pizarra)
> $$
> m(x,y)dx+n(x,y)dy=0\quad\Updownarrow\quad
> \begin{cases}\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)} & (1.2.1.a)\\[2mm] \dfrac{dx}{dy}=-\dfrac{n(x,y)}{m(x,y)} & (1.2.1.b)\end{cases}
> $$
> - $(1.2.1.a)\iff y=y(x)$ en $(a,b)$, $\exists\,y'=\dfrac{dy}{dx}$ en $(a,b)$, $(x,y(x))\in G$; $y'=-\dfrac{m(x,y)}{n(x,y)}$.
> - $(1.2.1.b)$: $x=x(y)$ en $(\alpha,\beta)$, $\exists\,x'=\dfrac{dx}{dy}$ en $(\alpha,\beta)$, $(x(y),y)\in G$; $x'=-\dfrac{n(x,y)}{m(x,y)}$.
>
> ([[Lec02.pdf#page=7|L2, diap. 7]])

> [!warning] ⟦S-L02P07⟧ Numeración
> En la pizarra estas ecuaciones llevan la etiqueta $(1.2.1.a)/(1.2.1.b)$ y en las diapositivas impresas $(1.2.2)/(1.2.3)$ ([[Lec02.pdf#page=8|L2, diap. 8]]). En adelante las notas usan la numeración impresa (1.2.2)/(1.2.3).
