---
id: Q53
type: exam-question
number: 53
original: Теорема о множестве решений линейной однородной системы.
status: draft
confidence: high
time_to_answer: 3 min
tags:
- exam
- ode/linear-systems
---
# Q53. Teorema del conjunto de soluciones de un sistema lineal homogéneo.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo.md`](<../../../diffeq/es/Preguntas/Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Un sistema es homogéneo si $`Q\equiv0`$: $`\frac{dx}{dt}=\mathbb{P}(t)x`$ ([L15, diap. 8](../Fuentes/Texto/Lec15-es.md#s8)). Teorema 4.2.1: el conjunto de sus soluciones es un espacio lineal; demostración: $`\frac{d(\alpha x)}{dt}=\mathbb{P}(\alpha x)`$ y $`\frac{d(x_1+x_2)}{dt}=\mathbb{P}(x_1+x_2)`$ ([L15, diap. 8](../Fuentes/Texto/Lec15-es.md#s8), [diap. 9](../Fuentes/Texto/Lec15-es.md#s9)).

## Respuesta detallada

### Definiciones

> **Sistema homogéneo (diapositiva «§2. Sistemas lineales homogéneos»)**
>
> Nuestro sistema es homogéneo si $`Q(t)\equiv0`$, es decir,
> ```math
> \frac{dx}{dt}=\mathbb{P}(t)x,\qquad x\in\mathbb{R}^n,\quad\mathbb{P}\in C([a,b]).
> ```
> ([L15, diap. 8](../Fuentes/Texto/Lec15-es.md#s8))
>
> *Bloque de: [Sistema lineal homogéneo](<../Conceptos/Sistema lineal homogéneo.md#def>)*

### Teorema

> **Teorema 4.2.1**
>
> El conjunto de soluciones de un sistema lineal homogéneo es un espacio lineal. ([L15, diap. 8](../Fuentes/Texto/Lec15-es.md#s8))
>
> *Bloque de: [Teorema del conjunto de soluciones de un sistema lineal homogéneo](<../Conceptos/Teorema del conjunto de soluciones de un sistema lineal homogéneo.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

**①** $`x(t)`$ es solución del sistema lineal homogéneo $`\dfrac{dx}{dt}=\mathbb{P}(t)x`$, $`x=(x_1,\dots,x_n)^T`$, $`\alpha\in\mathbb{R}^1`$:
```math
\frac{d(\alpha x)}{dt}=\alpha\frac{dx}{dt}=\alpha(\mathbb{P}(t)x)=\mathbb{P}(t)(\alpha x)\ \Rightarrow\ (\alpha x)\ \text{es solución.}
```
**②** $`x_1,x_2`$ son soluciones del sistema lineal homogéneo, es decir, $`\dfrac{dx_1}{dt}=\mathbb{P}(t)x_1`$, $`\dfrac{dx_2}{dt}=\mathbb{P}(t)x_2`$
```math
\Rightarrow\ \frac{d(x_1+x_2)}{dt}=\frac{dx_1}{dt}+\frac{dx_2}{dt}=\mathbb{P}(t)x_1+\mathbb{P}(t)x_2=\mathbb{P}(t)[x_1+x_2]\ \Rightarrow\ (x_1+x_2)\ \text{es solución.}\ ∎
```
([L15, diap. 9](../Fuentes/Texto/Lec15-es.md#s9))

*Bloque de: [Teorema del conjunto de soluciones de un sistema lineal homogéneo](<../Conceptos/Teorema del conjunto de soluciones de un sistema lineal homogéneo.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. La definición de sistema homogéneo.
2. Teorema 4.2.1.
3. Comprobación: producto por un número y suma de soluciones.

## Qué más pueden preguntar

- El análogo para una EDLH-$`n`$ es el corolario 3.2.1 ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5)).
- Dependencia lineal de funciones vectoriales ([L15, diap. 10](../Fuentes/Texto/Lec15-es.md#s10)).

## Errores típicos

- Se comprueban las dos propiedades: cierre respecto al producto por un número y respecto a la suma ([L15, diap. 9](../Fuentes/Texto/Lec15-es.md#s9)).

## Preguntas relacionadas

- [Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo](<Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md>) — Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.
- [Q41 Propiedades del operador L](<Q41 Propiedades del operador L.md>) — Propiedades del operador que genera las ecuaciones lineales homogéneas de orden n.

## Tarjetas

#flashcards/ode

- **¿Teorema 4.2.1?** — El conjunto de soluciones de un sistema lineal homogéneo es un espacio lineal ([L15, diap. 8](../Fuentes/Texto/Lec15-es.md#s8))

## Fuentes

- [L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5) · [transcripción Lec12, diapositiva 5](../Fuentes/Texto/Lec12-es.md#s5)
- [L15, diap. 8](../Fuentes/Texto/Lec15-es.md#s8) · [transcripción Lec15, diapositiva 8](../Fuentes/Texto/Lec15-es.md#s8)
- [L15, diap. 9](../Fuentes/Texto/Lec15-es.md#s9) · [transcripción Lec15, diapositiva 9](../Fuentes/Texto/Lec15-es.md#s9)
- [L15, diap. 10](../Fuentes/Texto/Lec15-es.md#s10) · [transcripción Lec15, diapositiva 10](../Fuentes/Texto/Lec15-es.md#s10)

Notas: [Sistema lineal homogéneo](<../Conceptos/Sistema lineal homogéneo.md>), [Teorema del conjunto de soluciones de un sistema lineal homogéneo](<../Conceptos/Teorema del conjunto de soluciones de un sistema lineal homogéneo.md>)
