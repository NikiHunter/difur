---
id: linear-ode-n
type: definition
aliases: [EDL-n, definición 3.1.1, definición 3.1.2, solución de una EDL-n, ED lineales de orden superior]
tags: [ode/linear-n]
sources: ["[[Lec11b.pdf#page=4]]", "[[Lec11b-es#^s4]]", "[[Lec11b.pdf#page=5]]", "[[Lec11b-es#^s5]]", "[[Lec11b.pdf#page=6]]", "[[Lec11b-es#^s6]]", "[[Lec11b.pdf#page=11]]", "[[Lec11b-es#^s11]]"]
prereqs: ["[[EDO de orden m]]"]
used_in: ["[[Problema de Cauchy para una EDL-n]]", "[[Ecuación lineal no homogénea de orden n]]", "[[Ecuación lineal homogénea de orden n]]", "[[Ejemplo — EDL-3]]"]
status: needs-check
---
# EDO lineal de orden n

El capítulo 3 del curso es «ED lineales de orden superior». ([[Lec11b.pdf#page=4|L11b, diap. 4]])

> [!definition] Definición 3.1.1
> Se llama ED lineal de orden $n$ (**EDL-$n$**) a una expresión
> $$
> x^{(n)}(t)+p_1(t)x^{(n-1)}(t)+\dots+p_n(t)x(t)=q(t),
> $$
> donde $p_1(t),\dots,p_n(t)\in C([a,b])$ son funciones dadas. ([[Lec11b.pdf#page=5|L11b, diap. 5]])

^def

> [!definition] Definición 3.1.2
> Una función $\varphi(t)$ se llama **solución de la EDL-$n$ en $(\alpha,\beta)$** si
> 1. $\varphi\in C^n((\alpha,\beta))$,
> 2. $\varphi^{(n)}(t)+p_1(t)\varphi^{(n-1)}(t)+\dots+p_n(t)\varphi(t)\equiv q(t)$, $\forall t\in(\alpha,\beta)$,
> 3. $(t,\varphi(t))\in G=(\alpha,\beta)\times\mathbb{R}$.
>
> ([[Lec11b.pdf#page=5|L11b, diap. 5]])

^def2

> [!warning] ⟦M-L11bP05⟧ Intervalos inconsistentes (abierto)
> Los coeficientes se dan en el segmento $[a,b]$, la solución en $(\alpha,\beta)$, y el [[Teorema de existencia y unicidad para EDL-n|teorema 3.1.1]] usa el intervalo $(a,b)$; la definición no dice nada de la continuidad de $q(t)$, aunque la demostración usa $\mathbb{Q}\in C((a,b))$ ([[Lec11b.pdf#page=11|L11b, diap. 11]]). Se transcribe como en la diapositiva. ([[Lec11b.pdf#page=5|L11b, diap. 5]])

Observación (pizarra): para una EDO $(t,\varphi(t))\in G\subset\mathbb{R}^2$ es un dominio arbitrario; para una EDL-$n$ $G=(\alpha,\beta)\times\mathbb{R}\subset\mathbb{R}^2$ es una franja vertical. ([[Lec11b.pdf#page=6|L11b, diap. 6]])

Ejemplo: [[Ejemplo — EDL-3]].
