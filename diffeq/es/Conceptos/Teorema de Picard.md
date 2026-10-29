---
id: picard-theorem
type: theorem
aliases: [teorema 2.4.1, teorema de existencia de Picard]
tags: [ode/picard]
sources: ["[[Lec08.pdf#page=4]]", "[[Lec08-es#^s4]]", "[[Lec08.pdf#page=5]]", "[[Lec08-es#^s5]]", "[[Lec08.pdf#page=6]]", "[[Lec08-es#^s6]]", "[[Lec08.pdf#page=7]]", "[[Lec08-es#^s7]]", "[[Lec08.pdf#page=8]]", "[[Lec08-es#^s8]]", "[[Lec08.pdf#page=11]]", "[[Lec08-es#^s11]]", "[[Lec09.pdf#page=4]]", "[[Lec09-es#^s4]]", "[[Lec09.pdf#page=5]]", "[[Lec09-es#^s5]]", "[[Lec09.pdf#page=8]]", "[[Lec09-es#^s8]]", "[[Lec09.pdf#page=10]]", "[[Lec09-es#^s10]]"]
prereqs: ["[[Problema de Cauchy para un sistema normal]]", "[[Condición de Lipschitz local]]", "[[Lema de las ecuaciones integrales equivalentes para sistemas]]", "[[Iteraciones de Picard]]", "[[Lema de las propiedades de las iteraciones de Picard]]", "[[Lema de la estimación de las iteraciones de Picard]]", "[[Lema de la convergencia uniforme de las iteraciones de Picard]]", "[[Lema del límite de las iteraciones de Picard]]"]
used_in: ["[[Condiciones necesarias y suficientes para prolongar una solución]]", "[[Teorema de existencia de una solución completa]]", "[[Teorema de existencia y unicidad]]", "[[Teorema de existencia y unicidad para EDL-n]]"]
status: verified
---
# Teorema de Picard

$$
\frac{dx}{dt}=f(t,x),\qquad f:G\subset\mathbb{R}^{n+1}_{t,x}\to\mathbb{R}^n
$$
([[Lec08.pdf#page=4|L8, diap. 4]])

> [!theorem] Teorema 2.4.1 (de Picard)
> Sean $f\in C(G)$, $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$.
>
> Entonces para $\forall(t_0,x_0)\in G$ existe una solución del problema de Cauchy para el sistema normal $\dfrac{dx}{dt}=f(t,x)$ con datos iniciales $(t_0,x_0)$. ([[Lec08.pdf#page=4|L8, diap. 4]], [[Lec09.pdf#page=4|L9, diap. 4]])

^thm

> [!proof]- Comienzo de la demostración (pizarras)
> Por el [[Lema de las ecuaciones integrales equivalentes para sistemas|lema 2.4.1]] el problema de Cauchy equivale a la ecuación integral $\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds$. ([[Lec08.pdf#page=5|L8, diap. 5]])
>
> $G$ es un conjunto abierto $\Rightarrow$ $\exists\,a,b>0$: $R=\{(t,x):|t-t_0|\le a,\ |x-x_0|\le b\}\subset G$. Por construcción $R$ es cerrado y acotado $\Rightarrow$ $R$ es compacto. $f\in C(G)$ (por hipótesis) $\Rightarrow$ $\exists M>0$: $\max\limits_{(t,x)\in R}|f(t,x)|\le M$
> $$
> \Downarrow\qquad\exists h:=\min\Bigl\{a,\frac bM\Bigr\}\ \Rightarrow\ [t_0-h,t_0+h]\ \text{es un intervalo de Peano.}
> $$
> Más exactamente, trabajaremos con $[t_0,t_0+h]$. ([[Lec08.pdf#page=6|L8, diap. 6]])
>
> Construimos la sucesión de [[Iteraciones de Picard|aproximaciones de Picard]] $\varphi_0(t),\varphi_1(t),\dots$: $\varphi_0(t)\equiv x_0$, $\varphi_{m+1}(t):=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds$. ([[Lec08.pdf#page=7|L8, diap. 7]])

^proof-start

> [!proof]- Esquema de los pasos siguientes
> 1. [[Lema de las propiedades de las iteraciones de Picard|Lema 2.4.2]]: todas las $\varphi_m$ están definidas y son continuas en $[t_0,t_0+h]$, y $(t,\varphi_m(t))\in R$. ([[Lec08.pdf#page=8|L8, diap. 8]])
> 2. [[Lema de la estimación de las iteraciones de Picard|Lema 2.4.3]]: $|\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\dfrac ML\dfrac{[L(t-t_0)]^{m+1}}{(m+1)!}$. ([[Lec08.pdf#page=11|L8, diap. 11]])
> 3. [[Lema de la convergencia uniforme de las iteraciones de Picard|Lema 2.4.4]]: $\varphi_m(t)\rightrightarrows\varphi(t)$ en $[t_0,t_0+h]$. ([[Lec09.pdf#page=5|L9, diap. 5]])
> 4. [[Lema del límite de las iteraciones de Picard|Lema 2.4.5]]: $\varphi(t)$ es solución de la ecuación integral. «¡Y el teorema de Picard queda demostrado!» ([[Lec09.pdf#page=8|L9, diap. 8]], [[Lec09.pdf#page=10|diap. 10]])

^proof-end

> [!gap] Lo que las diapositivas no demuestran
> La solución se construye solo en $[t_0,t_0+h]$ («Más exactamente, trabajaremos con $[t_0,t_0+h]$», [[Lec08.pdf#page=6|L8, diap. 6]]); el segmento $[t_0-h,t_0]$ no se trata.
