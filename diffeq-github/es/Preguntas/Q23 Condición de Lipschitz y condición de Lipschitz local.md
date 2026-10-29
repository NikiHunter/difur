---
id: Q23
type: exam-question
number: 23
original: Условие Липшица. Локальное условие Липшица.
status: draft
confidence: high
time_to_answer: 3 min
tags:
- exam
- ode/lipschitz
---
# Q23. La condición de Lipschitz. La condición de Lipschitz local.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q23 Condición de Lipschitz y condición de Lipschitz local.md`](<../../../diffeq/es/Preguntas/Q23 Condición de Lipschitz y condición de Lipschitz local.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> $`f\in\mathrm{Lip}_x(H)`$ si $`\exists L>0`$: $`|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|`$ para todos los $`(t,x^1),(t,x^2)\in H`$, puntos con el mismo $`t`$ ([L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4)). $`f\in\mathrm{Lip}_{x,loc}(H)`$ si todo punto $`(t^0,x^0)\in H`$ tiene un entorno $`U`$ con $`f\in\mathrm{Lip}_x(U)`$ ([L7, diap. 5](../Fuentes/Texto/Lec07-es.md#s5)).

## Respuesta detallada

### Definiciones

> **Definición 2.3.1**
>
> Diremos que una función $`f`$ satisface la **condición de Lipschitz respecto a la variable $`x`$ en $`H`$**
> ```math
> f\in\mathrm{Lip}_x(H),
> ```
> si $`\exists L>0`$ $`\forall(t,x^1),(t,x^2)\in H`$
> ```math
> |f(t,x^1)-f(t,x^2)|\leqslant L|x^1-x^2|.
> ```
> ([L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4))
>
> *Bloque de: [Condición de Lipschitz](<../Conceptos/Condición de Lipschitz.md#def>)*

> **Definición 2.3.2**
>
> Diremos que una función $`f`$ satisface **la condición de Lipschitz localmente en la variable $`x`$ en $`H`$**
> ```math
> f\in\mathrm{Lip}_{x,loc}(H),
> ```
> si $`\forall(t^0,x^0)\in H`$ existe un entorno $`U=U(t^0,x^0)`$ tal que $`f\in\mathrm{Lip}_x(U)`$. ([L7, diap. 5](../Fuentes/Texto/Lec07-es.md#s5))
>
> *Bloque de: [Condición de Lipschitz local](<../Conceptos/Condición de Lipschitz local.md#def>)*

## Esquema de la respuesta (qué decir, por orden)

1. $`f:G\subset\mathbb{R}^{m+1}_{t,x}\to\mathbb{R}^m`$, $`H\subset G`$.
2. La condición de Lipschitz global respecto a $`x`$ en $`H`$.
3. La local: un entorno de cada punto, cada uno con su propia constante.
4. Dónde se usa: Picard, unicidad.

## Qué más pueden preguntar

- Una condición suficiente de lipschitzianidad local es la continuidad de $`\frac{\partial f}{\partial x}`$, Q24 ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7)).
- La local implica la global en compactos, Q25 ([L7, diap. 11](../Fuentes/Texto/Lec07-es.md#s11)).
- La condición en el teorema de Picard y en el teorema de unicidad ([L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4), [L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4)).

## Errores típicos

- Se comparan los valores para el mismo $`t`$ ([L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4)).
- En la condición local cada entorno tiene su propia constante ([L7, diap. 5](../Fuentes/Texto/Lec07-es.md#s5)).

## Preguntas relacionadas

- [Q24 Criterio de lipschitzianidad local](<Q24 Criterio de lipschitzianidad local.md>) — Criterio de lipschitzianidad local para funciones.
- [Q25 Teorema de las funciones lipschitzianas en compactos](<Q25 Teorema de las funciones lipschitzianas en compactos.md>) — Teorema de las funciones lipschitzianas en compactos.
- [Q26 Teorema de Picard e inicio de su demostración](<Q26 Teorema de Picard e inicio de su demostración.md>) — Teorema de Picard y comienzo de su demostración.

## Tarjetas

#flashcards/ode

- **¿Condición de Lipschitz respecto a $`x`$ en $`H`$?** — $`\exists L>0`$: $`|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|`$ para todos los $`(t,x^1),(t,x^2)\in H`$ ([L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4))
- **¿Condición de Lipschitz local?** — Todo $`(t^0,x^0)\in H`$ tiene un entorno $`U`$ con $`f\in\mathrm{Lip}_x(U)`$ ([L7, diap. 5](../Fuentes/Texto/Lec07-es.md#s5))

## Fuentes

- [L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4) · [transcripción Lec07, diapositiva 4](../Fuentes/Texto/Lec07-es.md#s4)
- [L7, diap. 5](../Fuentes/Texto/Lec07-es.md#s5) · [transcripción Lec07, diapositiva 5](../Fuentes/Texto/Lec07-es.md#s5)
- [L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7) · [transcripción Lec07, diapositiva 7](../Fuentes/Texto/Lec07-es.md#s7)
- [L7, diap. 11](../Fuentes/Texto/Lec07-es.md#s11) · [transcripción Lec07, diapositiva 11](../Fuentes/Texto/Lec07-es.md#s11)
- [L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4) · [transcripción Lec08, diapositiva 4](../Fuentes/Texto/Lec08-es.md#s4)
- [L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4) · [transcripción Lec10, diapositiva 4](../Fuentes/Texto/Lec10-es.md#s4)

Notas: [Condición de Lipschitz](<../Conceptos/Condición de Lipschitz.md>), [Condición de Lipschitz local](<../Conceptos/Condición de Lipschitz local.md>)
