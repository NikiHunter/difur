---
id: Q38
type: exam-question
number: 38
original: Теорема о полном решении и компакте.
status: draft
confidence: low
time_to_answer: 2 min
tags:
- exam
- ode/extension
---
# Q38. Teorema de la solución completa y un compacto.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q38 Teorema de la solución completa y un compacto.md`](<../../../diffeq/es/Preguntas/Q38 Teorema de la solución completa y un compacto.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 2.6.3: si $`K\subset G`$ es un compacto (un conjunto cerrado y acotado) y $`\varphi`$ es una solución completa en $`(a,b)`$, entonces $`\exists\delta>0`$: $`(t,\varphi(t))\notin K`$ para $`t\in(a,a+\delta)\cup(b-\delta,b)`$; es decir, una solución completa abandona todo compacto al acercarse a los extremos del intervalo ([L11a, diap. 7](../Fuentes/Texto/Lec11a-es.md#s7)).

## Respuesta detallada

### Definiciones

> **Definición 2.6.2**
>
> Una solución $`\varphi(t)`$ de un sistema normal en $`(a,b)`$ se llama solución **completa (no prolongable)** si $`\varphi(t)`$ no puede prolongarse ni a la derecha más allá de $`b`$ ni a la izquierda más allá de $`a`$. ([L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4))
>
> *Bloque de: [Solución completa](<../Conceptos/Solución completa.md#def>)*

### Teorema

> **Teorema 2.6.3**
>
> Sea $`K`$ un compacto (anotación manuscrita: «un conjunto cerrado y acotado»), $`K\subset G`$, y sea $`\varphi(t)`$ una solución completa en $`(a,b)`$. Entonces $`\exists\delta>0`$ tal que
> ```math
> (t,\varphi(t))\notin K\qquad\forall t\in(a,a+\delta)\cup(b-\delta,b).
> ```
> ([L11a, diap. 7](../Fuentes/Texto/Lec11a-es.md#s7))
>
> *Bloque de: [Teorema de la solución completa y un compacto](<../Conceptos/Teorema de la solución completa y un compacto.md#thm>)*

> [!IMPORTANT]
> **Demostración del teorema 2.6.3**
>
> Las diapositivas no contienen la demostración ([L11a, diap. 7](../Fuentes/Texto/Lec11a-es.md#s7)).

## Esquema de la respuesta (qué decir, por orden)

1. Las definiciones de solución completa y de compacto.
2. El enunciado del teorema 2.6.3.
3. Sentido: una solución completa abandona todo compacto cerca de los extremos del intervalo.
4. La relación con la observación tras el teorema 2.6.1.

## Qué más pueden preguntar

- La observación sobre los casos de no prolongabilidad ([L10, diap. 14](../Fuentes/Texto/Lec10-es.md#s14)).
- Para sistemas lineales toda solución completa está definida en $`(a,b)`$ (teorema 4.1.1) ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7)).

## Errores típicos

- El enunciado trata de los extremos del intervalo de existencia de la solución completa ($`(a,a+\delta)`$ y $`(b-\delta,b)`$), no de todo el intervalo ([L11a, diap. 7](../Fuentes/Texto/Lec11a-es.md#s7)).

## Preguntas relacionadas

- [Q37 Teorema de existencia de una solución completa](<Q37 Teorema de existencia de una solución completa.md>) — Teorema de existencia de una solución completa.
- [Q36 Condiciones para prolongar una solución más allá de un punto](<Q36 Condiciones para prolongar una solución más allá de un punto.md>) — Condiciones necesarias y suficientes para prolongar una solución más allá de un punto.

## Tarjetas

#flashcards/ode

- **¿Teorema 2.6.3 de la solución completa y un compacto?** — $`\exists\delta>0`$: $`(t,\varphi(t))\notin K`$ para $`t\in(a,a+\delta)\cup(b-\delta,b)`$ ([L11a, diap. 7](../Fuentes/Texto/Lec11a-es.md#s7))

## Fuentes

- [L10, diap. 14](../Fuentes/Texto/Lec10-es.md#s14) · [transcripción Lec10, diapositiva 14](../Fuentes/Texto/Lec10-es.md#s14)
- [L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4) · [transcripción Lec11a, diapositiva 4](../Fuentes/Texto/Lec11a-es.md#s4)
- [L11a, diap. 7](../Fuentes/Texto/Lec11a-es.md#s7) · [transcripción Lec11a, diapositiva 7](../Fuentes/Texto/Lec11a-es.md#s7)
- [L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7) · [transcripción Lec15, diapositiva 7](../Fuentes/Texto/Lec15-es.md#s7)

Notas: [Solución completa](<../Conceptos/Solución completa.md>), [Teorema de la solución completa y un compacto](<../Conceptos/Teorema de la solución completa y un compacto.md>)
