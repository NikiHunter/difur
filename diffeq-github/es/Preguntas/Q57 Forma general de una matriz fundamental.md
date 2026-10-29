---
id: Q57
type: exam-question
number: 57
original: Общий вид фундаментальной матрицы.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/linear-systems
---
# Q57. Forma general de una matriz fundamental.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q57 Forma general de una matriz fundamental.md`](<../../../diffeq/es/Preguntas/Q57 Forma general de una matriz fundamental.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 4.2.5: todas las matrices fundamentales son $`\Phi(t)\mathbb{A}`$, donde $`\mathbb{A}`$ es una matriz constante $`n\times n`$ con $`\det\mathbb{A}\neq0`$ ([L15, diap. 20](../Fuentes/Texto/Lec15-es.md#s20)). ①: por el teorema 4.2.4 las columnas de otra matriz fundamental $`\Phi_1`$ son $`\Phi c_i`$, es decir, $`\Phi_1=\Phi\tilde C`$ y $`\det\tilde C\neq0`$ ([L15, diap. 21](../Fuentes/Texto/Lec15-es.md#s21)); ②: las columnas de $`\Phi\mathbb{A}`$ son combinaciones lineales de soluciones, y $`\det(\Phi\mathbb{A})=\det\Phi\det\mathbb{A}\neq0`$ ([L15, diap. 22](../Fuentes/Texto/Lec15-es.md#s22)).

## Respuesta detallada

### Teorema

> **Teorema 4.2.5**
>
> Sea $`\Phi(t)`$ una matriz fundamental. El conjunto de todas las matrices fundamentales coincide con el conjunto de las matrices de la forma
> ```math
> \{\Phi(t)\mathbb{A}:\ \mathbb{A}\ \text{es una matriz constante de tamaño}\ (n\times n),\ \det\mathbb{A}\neq0\}.
> ```
> ([L15, diap. 20](../Fuentes/Texto/Lec15-es.md#s20))
>
> *Bloque de: [Teorema de la forma general de una matriz fundamental](<../Conceptos/Teorema de la forma general de una matriz fundamental.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

**①** Sea $`\Phi_1(t)`$ otra matriz fundamental, $`\Phi_1(t)=(\varphi_1\ \varphi_2\ \dots\ \varphi_n)`$ (las columnas $`\Phi_1`$ son soluciones del sistema). Por el [teorema 4.2.4](<../Conceptos/Teorema de la solución general de un sistema lineal homogéneo.md>) $`\exists\,c_1,\dots,c_n\in\mathbb{R}^n`$ tales que $`\varphi_1=\Phi c_1`$, $`\varphi_2=\Phi c_2`$, …, $`\varphi_n=\Phi c_n`$. Pero entonces
```math
\Phi_1=(\Phi c_1\ \ \Phi c_2\ \dots\ \Phi c_n)=\Phi\cdot\tilde C,\qquad\underbrace{\det\Phi_1}_{\neq0}=\underbrace{\det\Phi}_{\neq0}\cdot\det\tilde C\ \Rightarrow\ \det\tilde C\neq0.
```
([L15, diap. 21](../Fuentes/Texto/Lec15-es.md#s21))

$`\Rightarrow`$ obtenemos que toda matriz fundamental $`\Phi_1`$ puede escribirse como $`\Phi_1=\Phi\cdot\tilde C`$.

**②** Recíprocamente: consideremos la matriz $`\Phi(t)\cdot\mathbb{A}`$, donde $`\det\mathbb{A}\neq0`$, $`\mathbb{A}`$ es una matriz constante $`(n\times n)`$ $`\Rightarrow`$ cada columna de $`\Phi(t)\cdot\mathbb{A}`$ es combinación lineal de soluciones;
```math
\det(\Phi\mathbb{A})=\underbrace{\det\Phi}_{\neq0}\cdot\underbrace{\det\mathbb{A}}_{\neq0}\ \Rightarrow\ \det(\Phi\mathbb{A})\neq0\ \Rightarrow\ \Phi\mathbb{A}\ \text{es una matriz fundamental.}\ ∎
```
([L15, diap. 22](../Fuentes/Texto/Lec15-es.md#s22))

*Bloque de: [Teorema de la forma general de una matriz fundamental](<../Conceptos/Teorema de la forma general de una matriz fundamental.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 4.2.5.
2. ① Toda $`\Phi_1=\Phi\tilde C`$ fundamental (teorema 4.2.4), $`\det\tilde C\neq0`$.
3. ② Toda $`\Phi\mathbb{A}`$ con $`\det\mathbb{A}\neq0`$ es fundamental.

## Qué más pueden preguntar

- Aplicación: la justificación de la matriz fundamental real ([L15, diap. 34](../Fuentes/Texto/Lec15-es.md#s34)).

## Errores típicos

- Hacen falta las dos inclusiones: toda matriz fundamental tiene la forma $`\Phi\tilde C`$, y toda $`\Phi\mathbb{A}`$ con $`\det\mathbb{A}\neq0`$ es fundamental ([L15, diap. 21](../Fuentes/Texto/Lec15-es.md#s21), [diap. 22](../Fuentes/Texto/Lec15-es.md#s22)).
- La matriz $`\mathbb{A}`$ es constante ([L15, diap. 20](../Fuentes/Texto/Lec15-es.md#s20)).

## Preguntas relacionadas

- [Q56 Solución general de un sistema lineal homogéneo](<Q56 Solución general de un sistema lineal homogéneo.md>) — Solución general de un sistema lineal homogéneo.
- [Q58 Teorema de las propiedades de la matriz fundamental](<Q58 Teorema de las propiedades de la matriz fundamental.md>) — Teorema de las propiedades de la matriz fundamental.
- [Q61 Justificación del método de Euler para sistemas lineales](<Q61 Justificación del método de Euler para sistemas lineales.md>) — Justificación del método de Euler para sistemas lineales.

## Tarjetas

#flashcards/ode

- **¿Forma general de una matriz fundamental (teorema 4.2.5)?** — $`\Phi(t)\mathbb{A}`$, $`\mathbb{A}`$ es una matriz constante $`n\times n`$, $`\det\mathbb{A}\neq0`$ ([L15, diap. 20](../Fuentes/Texto/Lec15-es.md#s20))

## Fuentes

- [L15, diap. 20](../Fuentes/Texto/Lec15-es.md#s20) · [transcripción Lec15, diapositiva 20](../Fuentes/Texto/Lec15-es.md#s20)
- [L15, diap. 21](../Fuentes/Texto/Lec15-es.md#s21) · [transcripción Lec15, diapositiva 21](../Fuentes/Texto/Lec15-es.md#s21)
- [L15, diap. 22](../Fuentes/Texto/Lec15-es.md#s22) · [transcripción Lec15, diapositiva 22](../Fuentes/Texto/Lec15-es.md#s22)
- [L15, diap. 34](../Fuentes/Texto/Lec15-es.md#s34) · [transcripción Lec15, diapositiva 34](../Fuentes/Texto/Lec15-es.md#s34)

Notas: [Teorema de la forma general de una matriz fundamental](<../Conceptos/Teorema de la forma general de una matriz fundamental.md>)
