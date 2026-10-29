---
id: integrating-factor
type: definition
status: verified
tags:
- ode/first-order-methods
---
# Factor integrante

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Factor integrante.md`](<../../../diffeq/es/Conceptos/Factor integrante.md>). Edite la fuente, no este archivo.

```math
m(x,y)dx+n(x,y)dy=0,\qquad m,n\in C^1(G) \qquad (1.3.1)
```
(impreso como $`C(G)`$, el superíndice $`1`$ está añadido a mano). ([L3, diap. 15](../Fuentes/Texto/Lec03-es.md#s15))

<a id="def"></a>

> **Definición 1.3.2**
>
> Una función $`\mu(x,y)`$ se llama **factor integrante** si $`\mu\in C^1(G)`$, $`\mu\neq0`$ y
> ```math
> \mu m\,dx+\mu n\,dy=0
> ```
> es una ecuación exacta. ([L3, diap. 15](../Fuentes/Texto/Lec03-es.md#s15))

Véase [Teorema de existencia de un factor integrante](<Teorema de existencia de un factor integrante.md>), [Método del factor integrante](<Método del factor integrante.md>).
