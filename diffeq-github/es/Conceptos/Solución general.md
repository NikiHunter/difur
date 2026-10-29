---
id: general-solution
type: definition
status: verified
tags:
- ode/first-order
---
# Solución general

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Solución general.md`](<../../../diffeq/es/Conceptos/Solución general.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Definición 1.1.7**
>
> $`\Phi(x,c)`$ se llama **solución general** en $`G`$ si
> 1. para todo $`c`$ fijo, $`\Phi(x,c)`$ es solución;
> 2. $`\forall(x_0,y_0)\in G`$ existe $`c_0`$ tal que $`\Phi(x,c_0)`$ es solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$.
>
> ([L1, diap. 14](../Fuentes/Texto/Lec01-es.md#s14))

<a id="def2"></a>

> **Solución particular**
>
> Si hay una solución general, entonces $`\Phi(x,c_0)`$ es una **solución particular**. ([L1, diap. 14](../Fuentes/Texto/Lec01-es.md#s14))

Ejemplo: para $`y'=2`$ la solución general es $`y=2x+c`$, $`c\in\mathbb{R}`$; la condición $`y(0)=4`$ selecciona la solución particular $`y=2x+4`$ — véase [Ejemplo — problema de Cauchy para y′ = 2](<../Ejemplos/Ejemplo — problema de Cauchy para y′ = 2.md>). ([L1, diap. 9](../Fuentes/Texto/Lec01-es.md#s9))
