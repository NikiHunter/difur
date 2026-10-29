---
id: solution-extension
type: definition
aliases: [definición 2.6.1, prolongabilidad de una solución, prolongable a la derecha más allá de b]
tags: [ode/extension]
sources: ["[[Lec10.pdf#page=9]]", "[[Lec10-es#^s9]]"]
prereqs: ["[[Solución de un sistema normal]]"]
used_in: ["[[Condiciones necesarias y suficientes para prolongar una solución]]", "[[Solución completa]]"]
status: verified
---
# Prolongación de una solución

Sea dado un sistema normal $\dfrac{dx}{dt}=f(t,x)$, $G\subset\mathbb{R}^{n+1}_{t,x}$ tal que $f\in C(G)$ y $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$. Sea $\varphi(t)$ una solución del sistema normal en $(a,b)$. ([[Lec10.pdf#page=9|L10, diap. 9]])

> [!definition] Definición 2.6.1
> Diremos que una solución $\varphi(t)$ es **prolongable a la derecha más allá del punto $b$** si $\exists\,\psi(t)$ es una solución en un intervalo $(a,b_1)$, $b_1>b$, tal que
> $$
> \varphi(t)=\psi(t)\qquad\forall t\in(a,b).
> $$
> La función $\psi(t)$ se llama **prolongación** de $\varphi(t)$ más allá del punto $b$. ([[Lec10.pdf#page=9|L10, diap. 9]])

^def
