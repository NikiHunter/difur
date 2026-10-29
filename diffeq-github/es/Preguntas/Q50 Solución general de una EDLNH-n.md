---
id: Q50
type: exam-question
number: 50
original: Общее решение линейного неоднородного дифференциального уравнения порядка n.
status: draft
confidence: high
time_to_answer: 4 min
tags:
- exam
- ode/linear-inhomogeneous
---
# Q50. Solución general de una ecuación diferencial lineal no homogénea de orden n.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q50 Solución general de una EDLNH-n.md`](<../../../diffeq/es/Preguntas/Q50 Solución general de una EDLNH-n.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Para una EDLNH-$`n`$ (3.4.1) con la ecuación homogénea asociada (3.4.2) ([L14, diap. 4](../Fuentes/Texto/Lec14-es.md#s4)): si $`y_1,\dots,y_n`$ es un SFS de (3.4.2) y $`\psi`$ es una solución particular de (3.4.1), toda solución de (3.4.1) se escribe de forma única como $`x=\psi+c_1y_1+\dots+c_ny_n`$ (teorema 3.4.1) ([L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5)). Demostración: $`x-\psi`$ es solución de la ecuación homogénea; después se aplica el teorema de la solución general de una EDLH-$`n`$ ([L14, diap. 6](../Fuentes/Texto/Lec14-es.md#s6)).

## Respuesta detallada

### Definiciones

> **EDLNH-$`n`$ y la EDLH-$`n`$ asociada (diapositiva «§4. Ecuaciones diferenciales lineales no homogéneas de orden n»)**
>
> ```math
> x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=q(t),\qquad(3.4.1)
> ```
> ```math
> p_1,\dots,p_n,q\in C(a,b).
> ```
> Consideremos la EDLH-$`n`$ asociada
> ```math
> x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0.\qquad(3.4.2)
> ```
> ([L14, diap. 4](../Fuentes/Texto/Lec14-es.md#s4))
>
> *Bloque de: [Ecuación lineal no homogénea de orden n](<../Conceptos/Ecuación lineal no homogénea de orden n.md#def>)*

### Teorema

> **Teorema 3.4.1**
>
> Sea $`y_1,\dots,y_n`$ un SFS de la ecuación lineal homogénea (3.4.2), y sea $`\psi(t)`$ una solución particular de la ecuación (3.4.1).
>
> Entonces para toda solución $`x(t)`$ de la ecuación (3.4.1) existe un único conjunto de constantes $`c_1,\dots,c_n`$ tal que
> ```math
> x(t)=\psi(t)+c_1y_1(t)+\dots+c_ny_n(t).
> ```
> ([L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5))
>
> *Bloque de: [Teorema de la solución general de una EDLNH-n](<../Conceptos/Teorema de la solución general de una EDLNH-n.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

$`\psi`$ es una solución particular, es decir,
```math
\psi^{(n)}+p_1\psi^{(n-1)}+\dots+p_n\psi=q\qquad(*)
```
Consideremos otra solución $`x=x(t)`$:
```math
x^{(n)}+p_1x^{(n-1)}+\dots+p_nx=q\qquad(**)
```
```math
(**)-(*)=(x-\psi)^{(n)}+p_1(x-\psi)^{(n-1)}+\dots+p_n(x-\psi)=0
```
$`\Rightarrow`$ $`(x-\psi)`$ es solución de la ecuación homogénea (3.4.2). Por el [[Teorema de la solución general de una EDLH-n|teorema sobre la solución general de una EDLH-$`n`$]] $`\Rightarrow`$ $`\exists`$ un único conjunto $`c_1,c_2,\dots,c_n`$:
```math
x-\psi\equiv c_1y_1+c_2y_2+\dots+c_ny_n.\ ∎
```
([L14, diap. 6](../Fuentes/Texto/Lec14-es.md#s6))

*Bloque de: [Teorema de la solución general de una EDLNH-n](<../Conceptos/Teorema de la solución general de una EDLNH-n.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. Las ecuaciones (3.4.1) y (3.4.2).
2. El enunciado del teorema 3.4.1.
3. La diferencia $`(**)-(*)`$: $`x-\psi`$ resuelve la homogénea.
4. Teorema 3.2.4 ⇒ un único conjunto $`c_i`$.

## Qué más pueden preguntar

- Cómo hallar una solución particular: método de Lagrange, Q51 ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7)).
- El análogo para sistemas es el teorema 4.3.1 ([L15, diap. 24](../Fuentes/Texto/Lec15-es.md#s24)).

## Errores típicos

- La unicidad de las constantes procede del teorema de la solución general de la ecuación homogénea ([L14, diap. 6](../Fuentes/Texto/Lec14-es.md#s6)).

## Preguntas relacionadas

- [Q45 Teorema de la solución general de una EDLH-n](<Q45 Teorema de la solución general de una EDLH-n.md>) — Teorema de la solución general de una EDLH-n.
- [Q51 Justificación del método de Lagrange](<Q51 Justificación del método de Lagrange.md>) — Justificación del método de Lagrange (método de variación de las constantes arbitrarias).
- [Q59 Solución general de un sistema lineal no homogéneo](<Q59 Solución general de un sistema lineal no homogéneo.md>) — Solución general de un sistema lineal no homogéneo.

## Tarjetas

#flashcards/ode

- **¿Solución general de una EDLNH-$`n`$ (teorema 3.4.1)?** — $`x=\psi+c_1y_1+\dots+c_ny_n`$, donde $`\psi`$ es una solución particular y $`y_i`$ es un SFS de la homogénea ([L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5))

## Fuentes

- [L14, diap. 4](../Fuentes/Texto/Lec14-es.md#s4) · [transcripción Lec14, diapositiva 4](../Fuentes/Texto/Lec14-es.md#s4)
- [L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5) · [transcripción Lec14, diapositiva 5](../Fuentes/Texto/Lec14-es.md#s5)
- [L14, diap. 6](../Fuentes/Texto/Lec14-es.md#s6) · [transcripción Lec14, diapositiva 6](../Fuentes/Texto/Lec14-es.md#s6)
- [L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7) · [transcripción Lec14, diapositiva 7](../Fuentes/Texto/Lec14-es.md#s7)
- [L15, diap. 24](../Fuentes/Texto/Lec15-es.md#s24) · [transcripción Lec15, diapositiva 24](../Fuentes/Texto/Lec15-es.md#s24)

Notas: [Ecuación lineal no homogénea de orden n](<../Conceptos/Ecuación lineal no homogénea de orden n.md>), [Teorema de la solución general de una EDLNH-n](<../Conceptos/Teorema de la solución general de una EDLNH-n.md>)
