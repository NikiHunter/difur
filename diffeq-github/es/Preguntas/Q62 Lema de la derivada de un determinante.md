---
id: Q62
type: exam-question
number: 62
original: Лемма о дифференцировании определителя.
status: draft
confidence: medium
time_to_answer: 3 min
tags:
- exam
- ode/liouville
---
# Q62. Lema de la derivada de un determinante.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q62 Lema de la derivada de un determinante.md`](<../../../diffeq/es/Preguntas/Q62 Lema de la derivada de un determinante.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Lema 4.5.1: la derivada del determinante $`\Delta(t)=\det(a_{ij}(t))`$ es la suma de $`n`$ determinantes, en el $`k`$-ésimo de los cuales se deriva la fila $`k`$-ésima ([L16, diap. 6](../Fuentes/Texto/Lec16-es.md#s6)). Demostración: $`\Delta=\sum(-1)^{\sigma}a_{1i_1}\cdots a_{ni_n}`$, y la derivada de cada producto es una suma de $`n`$ términos, en cada uno de los cuales se deriva un factor ([L16, diap. 7](../Fuentes/Texto/Lec16-es.md#s7)).

## Respuesta detallada

### Teorema

> **Lema 4.5.1**
>
> ```math
> \frac{d}{dt}\Delta(t)=\begin{vmatrix}\dot a_{11}(t)&\dots&\dot a_{1n}(t)\\ \dots&\dots&\dots\\ a_{n1}(t)&\dots&a_{nn}(t)\end{vmatrix}+\dots+\begin{vmatrix}a_{11}(t)&\dots&a_{1n}(t)\\ \dots&\dots&\dots\\ \dot a_{n1}(t)&\dots&\dot a_{nn}(t)\end{vmatrix}
> ```
> ([L16, diap. 6](../Fuentes/Texto/Lec16-es.md#s6))
>
> *Bloque de: [Lema de la derivada de un determinante](<../Conceptos/Lema de la derivada de un determinante.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

```math
\Delta(t)=\sum_{i_1\dots i_n}(-1)^{\sigma(i_1\dots i_n)}a_{1i_1}a_{2i_2}\dots a_{ni_n},
```
aquí $`\sigma`$ es la paridad de la permutación. Entonces
```math
\dot\Delta(t)=\sum_{i_1\dots i_n}(-1)^{\sigma(i_1\dots i_n)}\bigl[\dot a_{1i_1}a_{2i_2}\dots a_{ni_n}+a_{1i_1}\dot a_{2i_2}\dots a_{ni_n}+\dots+a_{1i_1}a_{2i_2}\dots\dot a_{ni_n}\bigr].\ ∎
```
([L16, diap. 7](../Fuentes/Texto/Lec16-es.md#s7))

*Bloque de: [Lema de la derivada de un determinante](<../Conceptos/Lema de la derivada de un determinante.md#proof>)*

</details>

> [!IMPORTANT]
> **El último paso**
>
> La pizarra no dice explícitamente que los grupos de términos son los desarrollos de determinantes con una fila derivada ([L16, diap. 7](../Fuentes/Texto/Lec16-es.md#s7)).

## Esquema de la respuesta (qué decir, por orden)

1. Un determinante $`\Delta(t)`$ con elementos funcionales.
2. El enunciado del lema 4.5.1.
3. Desarrollo por permutaciones y derivación de productos.
4. Reagrupación de los términos.

## Qué más pueden preguntar

- Aplicación: la demostración de la fórmula de Ostrogradski–Liouville ([L16, diap. 8](../Fuentes/Texto/Lec16-es.md#s8)).

## Errores típicos

- En cada término se deriva una fila, no todo el determinante a la vez ([L16, diap. 6](../Fuentes/Texto/Lec16-es.md#s6)).

## Preguntas relacionadas

- [Q63 Fórmula de Ostrogradski–Liouville](<Q63 Fórmula de Ostrogradski–Liouville.md>) — La fórmula de Ostrogradski–Liouville.
- [Q58 Teorema de las propiedades de la matriz fundamental](<Q58 Teorema de las propiedades de la matriz fundamental.md>) — Teorema de las propiedades de la matriz fundamental.

## Tarjetas

#flashcards/ode

- **¿Lema 4.5.1 de la derivada de un determinante?** — $`\Delta'(t)`$ = la suma de $`n`$ determinantes, en el $`k`$-ésimo de los cuales se deriva la fila $`k`$-ésima ([L16, diap. 6](../Fuentes/Texto/Lec16-es.md#s6))

## Fuentes

- [L16, diap. 6](../Fuentes/Texto/Lec16-es.md#s6) · [transcripción Lec16, diapositiva 6](../Fuentes/Texto/Lec16-es.md#s6)
- [L16, diap. 7](../Fuentes/Texto/Lec16-es.md#s7) · [transcripción Lec16, diapositiva 7](../Fuentes/Texto/Lec16-es.md#s7)
- [L16, diap. 8](../Fuentes/Texto/Lec16-es.md#s8) · [transcripción Lec16, diapositiva 8](../Fuentes/Texto/Lec16-es.md#s8)

Notas: [Lema de la derivada de un determinante](<../Conceptos/Lema de la derivada de un determinante.md>)
