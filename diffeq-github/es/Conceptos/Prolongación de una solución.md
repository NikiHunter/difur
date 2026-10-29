---
id: solution-extension
type: definition
status: verified
tags:
- ode/extension
---
# Prolongación de una solución

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Prolongación de una solución.md`](<../../../diffeq/es/Conceptos/Prolongación de una solución.md>). Edite la fuente, no este archivo.

Sea dado un sistema normal $`\dfrac{dx}{dt}=f(t,x)`$, $`G\subset\mathbb{R}^{n+1}_{t,x}`$ tal que $`f\in C(G)`$ y $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$. Sea $`\varphi(t)`$ una solución del sistema normal en $`(a,b)`$. ([L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9))

<a id="def"></a>

> **Definición 2.6.1**
>
> Diremos que una solución $`\varphi(t)`$ es **prolongable a la derecha más allá del punto $`b`$** si $`\exists\,\psi(t)`$ es una solución en un intervalo $`(a,b_1)`$, $`b_1>b`$, tal que
> ```math
> \varphi(t)=\psi(t)\qquad\forall t\in(a,b).
> ```
> La función $`\psi(t)`$ se llama **prolongación** de $`\varphi(t)`$ más allá del punto $`b`$. ([L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9))
