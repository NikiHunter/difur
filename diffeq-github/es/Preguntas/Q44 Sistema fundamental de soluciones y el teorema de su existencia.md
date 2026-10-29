---
id: Q44
type: exam-question
number: 44
original: Фундаментальная система решений. Теорема о существовании ФСР.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/linear-homogeneous
---
# Q44. Sistema fundamental de soluciones. Teorema de existencia de un SFS.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q44 Sistema fundamental de soluciones y el teorema de su existencia.md`](<../../../diffeq/es/Preguntas/Q44 Sistema fundamental de soluciones y el teorema de su existencia.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Un SFS es un conjunto de $`n`$ soluciones linealmente independientes de una EDLH-$`n`$ ([L12, diap. 13](../Fuentes/Texto/Lec12-es.md#s13)). Teorema 3.2.3: toda EDLH-$`n`$ tiene un SFS; demostración: las soluciones $`\varphi_k`$ de los problemas de Cauchy en el punto $`t_0`$ cuyos datos iniciales son la $`k`$-ésima columna unidad; su wronskiano es $`\mathcal W(t_0)=\det E=1\neq0`$, luego son linealmente independientes ([L12, diap. 14](../Fuentes/Texto/Lec12-es.md#s14)).

## Respuesta detallada

### Definiciones

> **Definición 3.2.2**
>
> Un conjunto de $`n`$ soluciones linealmente independientes de una EDLH-$`n`$ se llama **sistema fundamental de soluciones** (SFS). ([L12, diap. 13](../Fuentes/Texto/Lec12-es.md#s13))
>
> *Bloque de: [Sistema fundamental de soluciones](<../Conceptos/Sistema fundamental de soluciones.md#def>)*

### Teorema

> **Teorema 3.2.3**
>
> Toda EDLH-$`n`$ tiene un sistema fundamental de soluciones. ([L12, diap. 13](../Fuentes/Texto/Lec12-es.md#s13))
>
> *Bloque de: [Teorema de existencia de un sistema fundamental](<../Conceptos/Teorema de existencia de un sistema fundamental.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

Consideremos una EDLH-$`n`$ arbitraria en $`(a,b)`$. Planteamos para esta ecuación los siguientes problemas de Cauchy (en el punto $`t_0\in(a,b)`$):

| Problema de Cauchy 1 | Problema de Cauchy 2 | … | Problema de Cauchy $`n`$ |
|---|---|---|---|
| $`x_0=1`$, $`x_0'=0`$, …, $`x_0^{(n-1)}=0`$ | $`x_0=0`$, $`x_0'=1`$, …, $`x_0^{(n-1)}=0`$ | … | $`x_0=0`$, $`x_0'=0`$, …, $`x_0^{(n-1)}=1`$ |
| $`\Downarrow`$ $`\exists\,\varphi_1(t)`$ es solución del problema de Cauchy | $`\Downarrow`$ $`\exists\,\varphi_2(t)`$ | … | $`\Downarrow`$ $`\exists\,\varphi_n(t)`$ |

```math
\mathcal{W}(t_0)=\begin{vmatrix}1&0&\dots&0\\ 0&1&&0\\ \vdots&0&\ddots&\\ 0&0&&1\end{vmatrix}=1\neq0\ \Rightarrow\ \varphi_1,\varphi_2,\dots,\varphi_n\ \text{son linealmente independientes}\ \Rightarrow\ \text{SFS}.\ ∎
```
([L12, diap. 14](../Fuentes/Texto/Lec12-es.md#s14))

*Bloque de: [Teorema de existencia de un sistema fundamental](<../Conceptos/Teorema de existencia de un sistema fundamental.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. Definición 3.2.2.
2. Teorema 3.2.3.
3. $`n`$ problemas de Cauchy con columnas unidad como datos iniciales (existencia: teorema 3.1.1).
4. $`\mathcal W(t_0)=1\neq0`$ ⇒ independencia (corolario 3.2.2).

## Qué más pueden preguntar

- Por qué basta $`\mathcal W(t_0)\neq0`$: corolario 3.2.2 ([L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8)).
- Un SFS es una base del espacio de soluciones, Q45 ([L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4)).
- Existencia de soluciones de los problemas de Cauchy: teorema 3.1.1 ([L11b, diap. 8](../Fuentes/Texto/Lec11b-es.md#s8)).

## Errores típicos

- Un SFS consta exactamente de $`n`$ soluciones; $`n`$ es el orden de la ecuación ([L12, diap. 13](../Fuentes/Texto/Lec12-es.md#s13)).

## Preguntas relacionadas

- [Q43 Teorema de las propiedades del wronskiano](<Q43 Teorema de las propiedades del wronskiano.md>) — Teorema de las propiedades del determinante de Wronski.
- [Q45 Teorema de la solución general de una EDLH-n](<Q45 Teorema de la solución general de una EDLH-n.md>) — Teorema de la solución general de una EDLH-n.
- [Q55 Existencia de una matriz fundamental](<Q55 Existencia de una matriz fundamental.md>) — Existencia de una matriz fundamental.

## Tarjetas

#flashcards/ode

- **¿Qué es un SFS?** — Un conjunto de $`n`$ soluciones linealmente independientes de una EDLH-$`n`$ ([L12, diap. 13](../Fuentes/Texto/Lec12-es.md#s13))
- **¿Cómo se construye el SFS en el teorema 3.2.3?** — Soluciones de los problemas de Cauchy en $`t_0`$ con datos iniciales $`e_1,\dots,e_n`$; $`\mathcal W(t_0)=\det E=1`$ ([L12, diap. 14](../Fuentes/Texto/Lec12-es.md#s14))

## Fuentes

- [L11b, diap. 8](../Fuentes/Texto/Lec11b-es.md#s8) · [transcripción Lec11b, diapositiva 8](../Fuentes/Texto/Lec11b-es.md#s8)
- [L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8) · [transcripción Lec12, diapositiva 8](../Fuentes/Texto/Lec12-es.md#s8)
- [L12, diap. 13](../Fuentes/Texto/Lec12-es.md#s13) · [transcripción Lec12, diapositiva 13](../Fuentes/Texto/Lec12-es.md#s13)
- [L12, diap. 14](../Fuentes/Texto/Lec12-es.md#s14) · [transcripción Lec12, diapositiva 14](../Fuentes/Texto/Lec12-es.md#s14)
- [L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4) · [transcripción Lec13, diapositiva 4](../Fuentes/Texto/Lec13-es.md#s4)

Notas: [Sistema fundamental de soluciones](<../Conceptos/Sistema fundamental de soluciones.md>), [Teorema de existencia de un sistema fundamental](<../Conceptos/Teorema de existencia de un sistema fundamental.md>)
