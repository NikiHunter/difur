---
id: general-solution
type: definition
aliases: [solución particular, solución general en G]
tags: [ode/first-order]
sources: ["[[Lec01.pdf#page=9]]", "[[Lec01-es#^s9]]", "[[Lec01.pdf#page=14]]", "[[Lec01-es#^s14]]"]
prereqs: ["[[Problema de Cauchy]]"]
used_in: ["[[Ejemplo — problema de Cauchy para y′ = 2]]"]
status: verified
---
# Solución general

> [!definition] Definición 1.1.7
> $\Phi(x,c)$ se llama **solución general** en $G$ si
> 1. para todo $c$ fijo, $\Phi(x,c)$ es solución;
> 2. $\forall(x_0,y_0)\in G$ existe $c_0$ tal que $\Phi(x,c_0)$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$.
>
> ([[Lec01.pdf#page=14|L1, diap. 14]])

^def

> [!definition] Solución particular
> Si hay una solución general, entonces $\Phi(x,c_0)$ es una **solución particular**. ([[Lec01.pdf#page=14|L1, diap. 14]])

^def2

Ejemplo: para $y'=2$ la solución general es $y=2x+c$, $c\in\mathbb{R}$; la condición $y(0)=4$ selecciona la solución particular $y=2x+4$ — véase [[Ejemplo — problema de Cauchy para y′ = 2]]. ([[Lec01.pdf#page=9|L1, diap. 9]])
