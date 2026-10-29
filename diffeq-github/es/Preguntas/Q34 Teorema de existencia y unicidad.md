---
id: Q34
type: exam-question
number: 34
original: Теорема существования и единственности.
status: draft
confidence: low
time_to_answer: 3 min
tags:
- exam
- ode/uniqueness
---
# Q34. Teorema de existencia y unicidad.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q34 Teorema de existencia y unicidad.md`](<../../../diffeq/es/Preguntas/Q34 Teorema de existencia y unicidad.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 2.5.2: si $`f\in C(G)`$ y $`\frac{\partial f}{\partial x}\in C(G)`$, entonces para todo $`(t_0,x_0)\in G`$ el problema de Cauchy tiene solución y $`G`$ es un dominio de unicidad ([L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8)). Las diapositivas no dan la demostración; por el teorema 2.3.1, la condición $`\frac{\partial f}{\partial x}\in C(G)`$ implica $`f\in\mathrm{Lip}_{x,loc}(G)`$ ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7)).

## Respuesta detallada

### Teorema

> **Teorema 2.5.2**
>
> Sea dado un sistema normal
> ```math
> \frac{dx}{dt}=f(t,x),\qquad G\subset\mathbb{R}^{n+1}_{t,x}
> ```
> tal que $`f\in C(G)`$ y $`\dfrac{\partial f}{\partial x}\in C(G)`$.
>
> Entonces para $`\forall(t_0,x_0)\in G`$ existe una solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$, y $`G`$ es un dominio de unicidad. ([L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8))
>
> *Bloque de: [Teorema de existencia y unicidad](<../Conceptos/Teorema de existencia y unicidad.md#thm>)*

Cómo se relaciona el teorema con los teoremas 2.3.1, 2.4.1 y 2.5.1: véase el bloque «Complemento fuera del material de las clases» en la nota [Teorema de existencia y unicidad](<../Conceptos/Teorema de existencia y unicidad.md>) ([L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8)).

> [!IMPORTANT]
> **Demostración del teorema 2.5.2**
>
> La diapositiva solo da el enunciado ([L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8)).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 2.5.2.
2. La condición $`\partial f/\partial x\in C(G)`$ y el teorema 2.3.1.
3. Existencia: teorema de Picard; unicidad: teorema 2.5.1 (la relación no se desarrolla en las diapositivas).

## Qué más pueden preguntar

- Teorema 2.3.1: $`\frac{\partial f}{\partial x}\in C(G)\Rightarrow f\in\mathrm{Lip}_{x,loc}(G)`$ ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7)).
- Los teoremas de Picard y de unicidad ([L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4), [L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4)).
- Aplicación a una EDL-$`n`$: teorema 3.1.1 ([L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11)).

## Errores típicos

- En el teorema 2.5.2 la hipótesis es la continuidad de $`\frac{\partial f}{\partial x}`$, mientras que en el teorema 2.5.1 es la lipschitzianidad local ([L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4), [diap. 8](../Fuentes/Texto/Lec10-es.md#s8)).

## Preguntas relacionadas

- [Q33 Teorema de unicidad](<Q33 Teorema de unicidad.md>) — Teorema de unicidad.
- [Q26 Teorema de Picard e inicio de su demostración](<Q26 Teorema de Picard e inicio de su demostración.md>) — Teorema de Picard y comienzo de su demostración.
- [Q24 Criterio de lipschitzianidad local](<Q24 Criterio de lipschitzianidad local.md>) — Criterio de lipschitzianidad local para funciones.
- [Q40 Teorema de existencia y unicidad para EDL-n](<Q40 Teorema de existencia y unicidad para EDL-n.md>) — Teorema de existencia y unicidad para una EDL-n.

## Tarjetas

#flashcards/ode

- **¿Teorema de existencia y unicidad 2.5.2?** — $`f,\ \partial f/\partial x\in C(G)`$ ⇒ el problema de Cauchy tiene solución en todo punto y $`G`$ es un dominio de unicidad ([L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8))

## Fuentes

- [L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7) · [transcripción Lec07, diapositiva 7](../Fuentes/Texto/Lec07-es.md#s7)
- [L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4) · [transcripción Lec08, diapositiva 4](../Fuentes/Texto/Lec08-es.md#s4)
- [L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4) · [transcripción Lec10, diapositiva 4](../Fuentes/Texto/Lec10-es.md#s4)
- [L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8) · [transcripción Lec10, diapositiva 8](../Fuentes/Texto/Lec10-es.md#s8)
- [L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11) · [transcripción Lec11b, diapositiva 11](../Fuentes/Texto/Lec11b-es.md#s11)

Notas: [Teorema de existencia y unicidad](<../Conceptos/Teorema de existencia y unicidad.md>)
