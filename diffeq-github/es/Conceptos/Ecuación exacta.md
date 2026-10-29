---
id: exact-equation
type: definition
status: verified
tags:
- ode/first-order-methods
---
# Ecuación exacta

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Ecuación exacta.md`](<../../../diffeq/es/Conceptos/Ecuación exacta.md>). Edite la fuente, no este archivo.

```math
m(x,y)dx+n(x,y)dy=0,\qquad m,n\in C(G) \qquad (1.3.1)
```
([L3, diap. 8](../Fuentes/Texto/Lec03-es.md#s8))

<a id="def"></a>

> **Definición 1.3.1**
>
> La ecuación (1.3.1) se llama **ecuación exacta** (ecuación en diferenciales totales) si $`\exists`$ una función $`u(x,y)\in C^1(G)`$ tal que
> ```math
> \frac{\partial u}{\partial x}=m,\qquad\frac{\partial u}{\partial y}=n.
> ```
> ([L3, diap. 8](../Fuentes/Texto/Lec03-es.md#s8))

> [!TIP]
> **Observación (pizarra)**
>
> $`du=\dfrac{\partial u}{\partial x}dx+\dfrac{\partial u}{\partial y}dy`$ es la diferencial total de la función $`u`$. ([L3, diap. 9](../Fuentes/Texto/Lec03-es.md#s9))

Véase [Teorema de la integral de una ecuación exacta](<Teorema de la integral de una ecuación exacta.md>), [Criterio de ecuación exacta](<Criterio de ecuación exacta.md>), [Resolución de la ecuación exacta](<Resolución de la ecuación exacta.md>).
