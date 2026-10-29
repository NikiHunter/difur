---
id: Q55
type: exam-question
number: 55
original: Существование фундаментальной матрицы.
status: draft
confidence: high
time_to_answer: 4 min
tags:
- exam
- ode/linear-systems
---
# Q55. Existencia de una matriz fundamental.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q55 Existencia de una matriz fundamental.md`](<../../../diffeq/es/Preguntas/Q55 Existencia de una matriz fundamental.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Una matriz fundamental es la $`\Phi(t)=(x_1(t)\ \dots\ x_n(t))`$ de $`n`$ soluciones linealmente independientes de un sistema homogéneo ([L15, diap. 16](../Fuentes/Texto/Lec15-es.md#s16)). Teorema 4.2.3: existe; se toman las soluciones $`x_i`$ de los problemas de Cauchy con $`x_i(t_0)=e_i`$; $`\det\Phi(t_0)=\det E=1\neq0`$, luego las soluciones son independientes ([L15, diap. 16](../Fuentes/Texto/Lec15-es.md#s16), [diap. 17](../Fuentes/Texto/Lec15-es.md#s17)).

## Respuesta detallada

### Definiciones

> **Definición 4.2.3**
>
> Sean $`x_1(t),\dots,x_n(t)`$ soluciones linealmente independientes de un sistema lineal homogéneo en $`\mathbb{R}^n`$. La matriz
> ```math
> \Phi(t)=(x_1(t)\ \dots\ x_n(t))
> ```
> se llama **matriz fundamental**. ([L15, diap. 16](../Fuentes/Texto/Lec15-es.md#s16))
>
> *Bloque de: [Matriz fundamental](<../Conceptos/Matriz fundamental.md#def>)*

### Teorema

> **Teorema 4.2.3**
>
> Existe una matriz fundamental. ([L15, diap. 16](../Fuentes/Texto/Lec15-es.md#s16))
>
> *Bloque de: [Teorema de existencia de una matriz fundamental](<../Conceptos/Teorema de existencia de una matriz fundamental.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

Consideremos $`e_i=(0,\dots,1,\dots,0)^T`$ (el uno en la posición $`i`$), $`1\le i\le n`$; fijemos $`t_0\in(a,b)`$. Por el teorema de existencia de solución del problema de Cauchy con datos iniciales $`(t_0,e_i)`$ $`\Rightarrow`$ $`\exists\,x_i(t)`$: $`x_i(t_0)=e_i`$. Formemos la matriz $`\Phi(t)=(x_1(t)\ x_2(t)\ \dots\ x_n(t))`$:
```math
\det\Phi(t_0)=W(t_0)=\det(e_1\ e_2\ \dots\ e_n)=\det E=1\neq0
```
$`\Rightarrow`$ $`x_1(t),\dots,x_n(t)`$ son linealmente independientes $`\Rightarrow`$ $`\Phi(t)`$ es una matriz fundamental. ∎ ([L15, diap. 17](../Fuentes/Texto/Lec15-es.md#s17))

*Bloque de: [Teorema de existencia de una matriz fundamental](<../Conceptos/Teorema de existencia de una matriz fundamental.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. Definición 4.2.3.
2. Teorema 4.2.3.
3. Problemas de Cauchy con datos iniciales $`(t_0,e_i)`$.
4. $`W(t_0)=\det E=1`$ ⇒ independencia (corolario del teorema 4.2.2).

## Qué más pueden preguntar

- Por qué basta $`W(t_0)\neq0`$: corolario del teorema 4.2.2 ([L15, diap. 15](../Fuentes/Texto/Lec15-es.md#s15)).
- El análogo para una EDLH-$`n`$ es el teorema 3.2.3 ([L12, diap. 14](../Fuentes/Texto/Lec12-es.md#s14)).

## Errores típicos

- Existencia de soluciones de los problemas de Cauchy con datos iniciales $`(t_0,e_i)`$: por el teorema 4.1.1 ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7), [diap. 17](../Fuentes/Texto/Lec15-es.md#s17)).

## Preguntas relacionadas

- [Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo](<Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md>) — Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.
- [Q56 Solución general de un sistema lineal homogéneo](<Q56 Solución general de un sistema lineal homogéneo.md>) — Solución general de un sistema lineal homogéneo.
- [Q44 Sistema fundamental de soluciones y el teorema de su existencia](<Q44 Sistema fundamental de soluciones y el teorema de su existencia.md>) — Sistema fundamental de soluciones. Teorema de existencia de un SFS.

## Tarjetas

#flashcards/ode

- **¿Cómo se construye la matriz fundamental en el teorema 4.2.3?** — Soluciones $`x_i`$ con $`x_i(t_0)=e_i`$; $`\det\Phi(t_0)=\det E=1\neq0`$ ([L15, diap. 17](../Fuentes/Texto/Lec15-es.md#s17))

## Fuentes

- [L12, diap. 14](../Fuentes/Texto/Lec12-es.md#s14) · [transcripción Lec12, diapositiva 14](../Fuentes/Texto/Lec12-es.md#s14)
- [L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7) · [transcripción Lec15, diapositiva 7](../Fuentes/Texto/Lec15-es.md#s7)
- [L15, diap. 15](../Fuentes/Texto/Lec15-es.md#s15) · [transcripción Lec15, diapositiva 15](../Fuentes/Texto/Lec15-es.md#s15)
- [L15, diap. 16](../Fuentes/Texto/Lec15-es.md#s16) · [transcripción Lec15, diapositiva 16](../Fuentes/Texto/Lec15-es.md#s16)
- [L15, diap. 17](../Fuentes/Texto/Lec15-es.md#s17) · [transcripción Lec15, diapositiva 17](../Fuentes/Texto/Lec15-es.md#s17)

Notas: [Matriz fundamental](<../Conceptos/Matriz fundamental.md>), [Teorema de existencia de una matriz fundamental](<../Conceptos/Teorema de existencia de una matriz fundamental.md>)
