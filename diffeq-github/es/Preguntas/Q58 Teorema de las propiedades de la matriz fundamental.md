---
id: Q58
type: exam-question
number: 58
original: Теорема о свойствах фундаментальной матрицы.
status: draft
confidence: medium
time_to_answer: 3 min
tags:
- exam
- ode/linear-systems
---
# Q58. Teorema de las propiedades de la matriz fundamental.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q58 Teorema de las propiedades de la matriz fundamental.md`](<../../../diffeq/es/Preguntas/Q58 Teorema de las propiedades de la matriz fundamental.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 4.2.6: si $`\Phi`$ es una matriz fundamental del sistema $`\frac{dx}{dt}=\mathbb{P}(t)x`$, entonces $`\frac{d\Phi}{dt}=\mathbb{P}(t)\Phi`$; la demostración es columna a columna: $`\frac{d\varphi_i}{dt}=\mathbb{P}\varphi_i`$ ([L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23)). Además, $`\det\Phi(t)=W(t)\neq0`$ para todo $`t`$ (corolario del teorema 4.2.2) ([L15, diap. 15](../Fuentes/Texto/Lec15-es.md#s15)).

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

> **Teorema 4.2.6**
>
> $`\Phi`$ es una matriz fundamental $`\quad\Rightarrow\quad\dfrac{d\Phi}{dt}=\mathbb{P}(t)\Phi`$. ([L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23))
>
> *Bloque de: [Teorema de las propiedades de la matriz fundamental](<../Conceptos/Teorema de las propiedades de la matriz fundamental.md#thm>)*

> **Corolario**
>
> Los tres enunciados siguientes son equivalentes.
> 1. $`x_1(t),\dots,x_n(t)`$ son linealmente independientes en $`(a,b)`$;
> 2. $`W(t)\neq0`$ $`\forall t\in(a,b)`$;
> 3. $`\exists\,t_0\in(a,b)`$ tal que $`W(t_0)\neq0`$.
>
> ([L15, diap. 15](../Fuentes/Texto/Lec15-es.md#s15))
>
> *Bloque de: [Teorema de las propiedades de las soluciones de un sistema lineal homogéneo](<../Conceptos/Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md#cor>)*

### Demostración

<details>
<summary><b>Demostración (manuscrita, en la diapositiva)</b></summary>

Sea $`\Phi=(\varphi_1,\varphi_2,\dots,\varphi_n)`$:
```math
\frac{d\Phi}{dt}=\Bigl(\frac{d\varphi_1}{dt}\ \ \frac{d\varphi_2}{dt}\ \dots\ \frac{d\varphi_n}{dt}\Bigr)=(\mathbb{P}(t)\varphi_1\ \ \mathbb{P}(t)\varphi_2\ \dots\ \mathbb{P}(t)\varphi_n)=\mathbb{P}(t)\Phi.\ ∎
```
([L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23))

*Bloque de: [Teorema de las propiedades de la matriz fundamental](<../Conceptos/Teorema de las propiedades de la matriz fundamental.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. La definición de matriz fundamental.
2. Teorema 4.2.6: la ecuación matricial.
3. La demostración columna a columna.
4. No degeneración de $`\Phi(t)`$.

## Qué más pueden preguntar

- Se usa en el método de Lagrange para sistemas ([L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26)).
- La fórmula de Ostrogradski–Liouville para $`\det\Phi`$ ([L16, diap. 5](../Fuentes/Texto/Lec16-es.md#s5)).

## Errores típicos

- Las «propiedades de la matriz fundamental» en las diapositivas son el teorema 4.2.6 de la ecuación matricial; la no degeneración procede del corolario del teorema 4.2.2 ([L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23), [diap. 15](../Fuentes/Texto/Lec15-es.md#s15)).

## Preguntas relacionadas

- [Q57 Forma general de una matriz fundamental](<Q57 Forma general de una matriz fundamental.md>) — Forma general de una matriz fundamental.
- [Q60 Justificación del método de Lagrange para sistemas lineales](<Q60 Justificación del método de Lagrange para sistemas lineales.md>) — Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).
- [Q63 Fórmula de Ostrogradski–Liouville](<Q63 Fórmula de Ostrogradski–Liouville.md>) — La fórmula de Ostrogradski–Liouville.

## Tarjetas

#flashcards/ode

- **¿Teorema 4.2.6?** — $`\Phi`$ es una matriz fundamental ⇒ $`\frac{d\Phi}{dt}=\mathbb{P}(t)\Phi`$ ([L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23))

## Fuentes

- [L15, diap. 15](../Fuentes/Texto/Lec15-es.md#s15) · [transcripción Lec15, diapositiva 15](../Fuentes/Texto/Lec15-es.md#s15)
- [L15, diap. 16](../Fuentes/Texto/Lec15-es.md#s16) · [transcripción Lec15, diapositiva 16](../Fuentes/Texto/Lec15-es.md#s16)
- [L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23) · [transcripción Lec15, diapositiva 23](../Fuentes/Texto/Lec15-es.md#s23)
- [L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26) · [transcripción Lec15, diapositiva 26](../Fuentes/Texto/Lec15-es.md#s26)
- [L16, diap. 5](../Fuentes/Texto/Lec16-es.md#s5) · [transcripción Lec16, diapositiva 5](../Fuentes/Texto/Lec16-es.md#s5)

Notas: [Matriz fundamental](<../Conceptos/Matriz fundamental.md>), [Teorema de las propiedades de la matriz fundamental](<../Conceptos/Teorema de las propiedades de la matriz fundamental.md>), [Teorema de las propiedades de las soluciones de un sistema lineal homogéneo](<../Conceptos/Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md>)
