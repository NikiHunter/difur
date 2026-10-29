---
id: normal-system-solution
type: definition
aliases: [definición 2.1.3, definición 2.2.2, solución del sistema (2.1.1)]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=6]]", "[[Lec06-es#^s6]]", "[[Lec06.pdf#page=15]]", "[[Lec06-es#^s15]]"]
prereqs: ["[[Sistema normal]]", "[[Forma vectorial de un sistema normal]]"]
used_in: ["[[Problema de Cauchy para un sistema normal]]", "[[Prolongación de una solución]]", "[[Reducción de una EDO de orden m a un sistema normal]]"]
status: verified
---
# Solución de un sistema normal

> [!definition] Definición 2.1.3 (por componentes)
> Se llama solución del sistema normal (2.1.1) en $(a,b)$ a una colección de funciones $x_1(t),\dots,x_m(t)$ tales que
> 1. $x_1(t),\dots,x_m(t)$ son derivables;
> 2. $(t,x_1(t),\dots,x_m(t))\in G$, $\forall t\in(a,b)$;
> 3. $\dfrac{dx_i}{dt}=f_i(t,x_1(t),\dots,x_m(t))$, $\forall t\in(a,b)$, $\forall i=1,\dots,m$.
>
> ([[Lec06.pdf#page=6|L6, diap. 6]])

^def

> [!definition] Definición 2.2.2 (en notación vectorial)
> Se llama solución del sistema normal $\dfrac{dx}{dt}=f(t,x)$ a una función vectorial $x:(a,b)\to\mathbb{R}^m$ tal que
> 1. $x(t)$ es derivable en $(a,b)$,
> 2. $(t,x(t))\in G$,
> 3. $\dfrac{dx}{dt}=f(t,x)$ $\forall t\in(a,b)$.
>
> ([[Lec06.pdf#page=15|L6, diap. 15]])

^def2
