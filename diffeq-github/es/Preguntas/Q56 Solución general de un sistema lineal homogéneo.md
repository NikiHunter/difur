---
id: Q56
type: exam-question
number: 56
original: Общее решение линейной однородной системы.
status: draft
confidence: high
time_to_answer: 4 min
tags:
- exam
- ode/linear-systems
---
# Q56. Solución general de un sistema lineal homogéneo.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q56 Solución general de un sistema lineal homogéneo.md`](<../../../diffeq/es/Preguntas/Q56 Solución general de un sistema lineal homogéneo.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 4.2.4: si $`\Phi(t)`$ es una matriz fundamental, para toda solución $`x(t)`$ del sistema homogéneo existe un único $`c\in\mathbb{R}^n`$ con $`x(t)=\Phi(t)c`$ ([L15, diap. 18](../Fuentes/Texto/Lec15-es.md#s18)). Demostración: el sistema $`\Phi(t_0)C=x(t_0)`$ tiene solución única porque $`\det\Phi(t_0)=W(t_0)\neq0`$; $`\varphi=\Phi C^*`$ es una solución con el mismo valor en $`t_0`$, así que por la unicidad $`\varphi\equiv x`$ ([L15, diap. 19](../Fuentes/Texto/Lec15-es.md#s19)).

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

> **Teorema 4.2.4**
>
> Sea $`\Phi(t)`$ una matriz fundamental. Para toda solución $`x(t)`$ del sistema lineal homogéneo $`\exists`$ un único vector $`c\in\mathbb{R}^n`$ tal que
> ```math
> x(t)=\Phi(t)\cdot c.
> ```
> ([L15, diap. 18](../Fuentes/Texto/Lec15-es.md#s18))
>
> *Bloque de: [Teorema de la solución general de un sistema lineal homogéneo](<../Conceptos/Teorema de la solución general de un sistema lineal homogéneo.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

Sea $`x(t)`$ una solución del sistema lineal homogéneo y sea $`t_0\in(a,b)`$. Consideremos el sistema algebraico lineal $`\Phi(t_0)\cdot C=x(t_0)`$. $`\det\Phi(t_0)=W(t_0)\neq0`$ $`\Rightarrow`$ $`\exists!`$ una solución $`C^*\in\mathbb{R}^n`$: $`\Phi(t_0)\cdot C^*=x(t_0)`$. Consideremos $`\varphi(t)=\Phi(t)\cdot C^*`$:
```math
\left.\begin{array}{l}\varphi(t_0)=\Phi(t_0)\cdot C^*=x(t_0)\\ \varphi(t)\ \text{es solución del sistema lineal homogéneo}\end{array}\right\}\Rightarrow\ \text{por la unicidad}\ \varphi(t)\equiv x(t)\ \forall t.\ ∎
```
([L15, diap. 19](../Fuentes/Texto/Lec15-es.md#s19))

*Bloque de: [Teorema de la solución general de un sistema lineal homogéneo](<../Conceptos/Teorema de la solución general de un sistema lineal homogéneo.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 4.2.4.
2. El sistema algebraico en $`t_0`$, $`\det\Phi(t_0)\neq0`$.
3. $`\varphi=\Phi C^*`$ es solución; coincidencia en $`t_0`$.
4. Unicidad ⇒ $`\varphi\equiv x`$.

## Qué más pueden preguntar

- El análogo para una EDLH-$`n`$ es el teorema 3.2.4 ([L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4)).
- La forma general de una matriz fundamental — Q57 ([L15, diap. 20](../Fuentes/Texto/Lec15-es.md#s20)).

## Errores típicos

- $`\Phi c`$ es combinación lineal de soluciones y, por tanto, también es solución (teorema 4.2.1) ([L15, diap. 8](../Fuentes/Texto/Lec15-es.md#s8)).

## Preguntas relacionadas

- [Q55 Existencia de una matriz fundamental](<Q55 Existencia de una matriz fundamental.md>) — Existencia de una matriz fundamental.
- [Q57 Forma general de una matriz fundamental](<Q57 Forma general de una matriz fundamental.md>) — Forma general de una matriz fundamental.
- [Q59 Solución general de un sistema lineal no homogéneo](<Q59 Solución general de un sistema lineal no homogéneo.md>) — Solución general de un sistema lineal no homogéneo.
- [Q45 Teorema de la solución general de una EDLH-n](<Q45 Teorema de la solución general de una EDLH-n.md>) — Teorema de la solución general de una EDLH-n.

## Tarjetas

#flashcards/ode

- **¿Solución general de un sistema lineal homogéneo?** — $`x(t)=\Phi(t)c`$, con $`c\in\mathbb{R}^n`$ único para cada solución ([L15, diap. 18](../Fuentes/Texto/Lec15-es.md#s18))

## Fuentes

- [L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4) · [transcripción Lec13, diapositiva 4](../Fuentes/Texto/Lec13-es.md#s4)
- [L15, diap. 8](../Fuentes/Texto/Lec15-es.md#s8) · [transcripción Lec15, diapositiva 8](../Fuentes/Texto/Lec15-es.md#s8)
- [L15, diap. 16](../Fuentes/Texto/Lec15-es.md#s16) · [transcripción Lec15, diapositiva 16](../Fuentes/Texto/Lec15-es.md#s16)
- [L15, diap. 18](../Fuentes/Texto/Lec15-es.md#s18) · [transcripción Lec15, diapositiva 18](../Fuentes/Texto/Lec15-es.md#s18)
- [L15, diap. 19](../Fuentes/Texto/Lec15-es.md#s19) · [transcripción Lec15, diapositiva 19](../Fuentes/Texto/Lec15-es.md#s19)
- [L15, diap. 20](../Fuentes/Texto/Lec15-es.md#s20) · [transcripción Lec15, diapositiva 20](../Fuentes/Texto/Lec15-es.md#s20)

Notas: [Matriz fundamental](<../Conceptos/Matriz fundamental.md>), [Teorema de la solución general de un sistema lineal homogéneo](<../Conceptos/Teorema de la solución general de un sistema lineal homogéneo.md>)
