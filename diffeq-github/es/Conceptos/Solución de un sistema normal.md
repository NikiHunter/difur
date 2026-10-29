---
id: normal-system-solution
type: definition
status: verified
tags:
- ode/normal-systems
---
# Solución de un sistema normal

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Solución de un sistema normal.md`](<../../../diffeq/es/Conceptos/Solución de un sistema normal.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Definición 2.1.3 (por componentes)**
>
> Se llama solución del sistema normal (2.1.1) en $`(a,b)`$ a una colección de funciones $`x_1(t),\dots,x_m(t)`$ tales que
> 1. $`x_1(t),\dots,x_m(t)`$ son derivables;
> 2. $`(t,x_1(t),\dots,x_m(t))\in G`$, $`\forall t\in(a,b)`$;
> 3. $`\dfrac{dx_i}{dt}=f_i(t,x_1(t),\dots,x_m(t))`$, $`\forall t\in(a,b)`$, $`\forall i=1,\dots,m`$.
>
> ([L6, diap. 6](../Fuentes/Texto/Lec06-es.md#s6))

<a id="def2"></a>

> **Definición 2.2.2 (en notación vectorial)**
>
> Se llama solución del sistema normal $`\dfrac{dx}{dt}=f(t,x)`$ a una función vectorial $`x:(a,b)\to\mathbb{R}^m`$ tal que
> 1. $`x(t)`$ es derivable en $`(a,b)`$,
> 2. $`(t,x(t))\in G`$,
> 3. $`\dfrac{dx}{dt}=f(t,x)`$ $`\forall t\in(a,b)`$.
>
> ([L6, diap. 15](../Fuentes/Texto/Lec06-es.md#s15))
