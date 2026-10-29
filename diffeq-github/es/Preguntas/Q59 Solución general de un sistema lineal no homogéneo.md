---
id: Q59
type: exam-question
number: 59
original: Общее решение линейной неоднородной системы.
status: draft
confidence: high
time_to_answer: 4 min
tags:
- exam
- ode/linear-systems
---
# Q59. Solución general de un sistema lineal no homogéneo.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q59 Solución general de un sistema lineal no homogéneo.md`](<../../../diffeq/es/Preguntas/Q59 Solución general de un sistema lineal no homogéneo.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Para el sistema (4.3.1) $`\frac{dx}{dt}=\mathbb{P}x+Q`$ y el homogéneo (4.3.2) $`\frac{dx}{dt}=\mathbb{P}x`$: si $`\varphi`$ es solución de (4.3.1) y $`\Phi`$ es una matriz fundamental de (4.3.2), toda solución de (4.3.1) se escribe de forma única como $`x=\Phi(t)c+\varphi(t)`$ (teorema 4.3.1) ([L15, diap. 24](../Fuentes/Texto/Lec15-es.md#s24)). Demostración: $`x-\varphi`$ resuelve el sistema homogéneo; después se aplica el teorema 4.2.4 ([L15, diap. 25](../Fuentes/Texto/Lec15-es.md#s25)).

## Respuesta detallada

### Definiciones

> **Sistema no homogéneo y el homogéneo asociado (diapositiva «§3. Sistemas lineales no homogéneos»)**
>
> ```math
> \frac{dx}{dt}=\mathbb{P}(t)x+Q(t),\qquad Q(t)\in\mathbb{R}^n,\qquad(4.3.1)
> ```
> ```math
> \frac{dx}{dt}=\mathbb{P}(t)x.\qquad(4.3.2)
> ```
> ([L15, diap. 24](../Fuentes/Texto/Lec15-es.md#s24))
>
> *Bloque de: [Sistema lineal no homogéneo](<../Conceptos/Sistema lineal no homogéneo.md#def>)*

### Teorema

> **Teorema 4.3.1**
>
> Sea $`\varphi(t)`$ una solución del sistema (4.3.1) y sea $`\Phi(t)`$ una matriz fundamental del sistema homogéneo (4.3.2).
>
> Entonces para toda solución $`x(t)`$ del sistema (4.3.1) *existe un único* vector $`c\in\mathbb{R}^n`$ tal que
> ```math
> x(t)=\Phi(t)c+\varphi(t).
> ```
> ([L15, diap. 24](../Fuentes/Texto/Lec15-es.md#s24))
>
> *Bloque de: [Teorema de la solución general de un sistema lineal no homogéneo](<../Conceptos/Teorema de la solución general de un sistema lineal no homogéneo.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

Sea $`x(t)`$ una solución arbitraria del sistema lineal no homogéneo $`\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)`$, y sea $`\varphi(t)`$ una solución particular del sistema lineal no homogéneo $`\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)`$:
```math
\left.\begin{array}{l}\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)\\[2mm] \dfrac{d\varphi}{dt}=\mathbb{P}(t)\varphi+Q(t)\end{array}\right\}\Rightarrow\ \frac{d(x-\varphi)}{dt}=\mathbb{P}(t)\cdot(x-\varphi)
\ \Rightarrow\ \exists!\,c\in\mathbb{R}^n:\ x-\varphi=\Phi(t)c.\ ∎
```
([L15, diap. 25](../Fuentes/Texto/Lec15-es.md#s25))

*Bloque de: [Teorema de la solución general de un sistema lineal no homogéneo](<../Conceptos/Teorema de la solución general de un sistema lineal no homogéneo.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. Los sistemas (4.3.1) y (4.3.2).
2. El enunciado del teorema 4.3.1.
3. $`x-\varphi`$ es solución del sistema homogéneo.
4. Teorema 4.2.4 ⇒ un único $`c`$.

## Qué más pueden preguntar

- Cómo hallar una solución particular: método de Lagrange para sistemas, Q60 ([L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26)).
- Un ejemplo con $`\mathbb{A}=\begin{pmatrix}1&2\\ 2&1\end{pmatrix}`$ ([L16, diap. 16](../Fuentes/Texto/Lec16-es.md#s16)).
- El análogo para una EDLNH-$`n`$ es el teorema 3.4.1 ([L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5)).

## Errores típicos

- El último paso de la pizarra se apoya en el teorema 4.2.4 sin citarlo explícitamente ([L15, diap. 25](../Fuentes/Texto/Lec15-es.md#s25)).

## Preguntas relacionadas

- [Q56 Solución general de un sistema lineal homogéneo](<Q56 Solución general de un sistema lineal homogéneo.md>) — Solución general de un sistema lineal homogéneo.
- [Q60 Justificación del método de Lagrange para sistemas lineales](<Q60 Justificación del método de Lagrange para sistemas lineales.md>) — Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).
- [Q50 Solución general de una EDLNH-n](<Q50 Solución general de una EDLNH-n.md>) — Solución general de una ecuación diferencial lineal no homogénea de orden n.

## Tarjetas

#flashcards/ode

- **¿Solución general de un sistema lineal no homogéneo?** — $`x=\Phi(t)c+\varphi(t)`$, donde $`\varphi`$ es una solución particular y $`\Phi`$ es una matriz fundamental del homogéneo ([L15, diap. 24](../Fuentes/Texto/Lec15-es.md#s24))

## Fuentes

- [L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5) · [transcripción Lec14, diapositiva 5](../Fuentes/Texto/Lec14-es.md#s5)
- [L15, diap. 24](../Fuentes/Texto/Lec15-es.md#s24) · [transcripción Lec15, diapositiva 24](../Fuentes/Texto/Lec15-es.md#s24)
- [L15, diap. 25](../Fuentes/Texto/Lec15-es.md#s25) · [transcripción Lec15, diapositiva 25](../Fuentes/Texto/Lec15-es.md#s25)
- [L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26) · [transcripción Lec15, diapositiva 26](../Fuentes/Texto/Lec15-es.md#s26)
- [L16, diap. 16](../Fuentes/Texto/Lec16-es.md#s16) · [transcripción Lec16, diapositiva 16](../Fuentes/Texto/Lec16-es.md#s16)

Notas: [Sistema lineal no homogéneo](<../Conceptos/Sistema lineal no homogéneo.md>), [Teorema de la solución general de un sistema lineal no homogéneo](<../Conceptos/Teorema de la solución general de un sistema lineal no homogéneo.md>)
