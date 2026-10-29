---
id: integral-equation-solution
type: definition
status: verified
tags:
- ode/peano
---
# Solución de la ecuación integral

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Solución de la ecuación integral.md`](<../../../diffeq/es/Conceptos/Solución de la ecuación integral.md>). Edite la fuente, no este archivo.

```math
\varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds \qquad (1.4.2)
```
— en la diapositiva impresa, bajo la integral aparece $`f(x,\varphi(s))`$ ⟦F-L04P08⟧. ([L4, diap. 8](../Fuentes/Texto/Lec04-es.md#s8))

<a id="def"></a>

> **Definición 1.4.1**
>
> Una función $`\varphi=\varphi(t)`$ se llama **solución de la ecuación integral (1.4.2) en $`(a,b)`$** si
> - $`\varphi\in C(a,b)`$;
> - $`(t,\varphi(t))\in G`$, $`t\in(a,b)`$;
> - $`\forall t\in(a,b)`$ se cumple la igualdad (1.4.2).
>
> ([L4, diap. 8](../Fuentes/Texto/Lec04-es.md#s8))

> [!WARNING]
> **⟦F-L04P08⟧ Errata en la diapositiva: $`f(x,\varphi(s))`$ (corrección aceptada, marcada)**
>
> Al cotejar con la imagen se comprobó que $`f(x,\varphi(s))`$ está impreso en la propia diapositiva y no es solo un error de la capa de texto. En las pizarras ([L4, diap. 10](../Fuentes/Texto/Lec04-es.md#s10), [diap. 11](../Fuentes/Texto/Lec04-es.md#s11)) y en la demostración del teorema de Peano aparece siempre $`f(s,\varphi(s))`$; aquí se usa esa notación. ([L4, diap. 8](../Fuentes/Texto/Lec04-es.md#s8))
