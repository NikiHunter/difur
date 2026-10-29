---
id: Q35
type: exam-question
number: 35
original: Продолжимость решений.
status: draft
confidence: high
time_to_answer: 3 min
tags:
- exam
- ode/extension
---
# Q35. Prolongación de soluciones.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q35 Prolongación de soluciones.md`](<../../../diffeq/es/Preguntas/Q35 Prolongación de soluciones.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Sean $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$, y sea $`\varphi`$ una solución en $`(a,b)`$. $`\varphi`$ es prolongable a la derecha más allá del punto $`b`$ si existe una solución $`\psi`$ en $`(a,b_1)`$, $`b_1>b`$, que coincide con $`\varphi`$ en $`(a,b)`$; $`\psi`$ es una prolongación de $`\varphi`$ más allá de $`b`$ ([L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9)). Una solución que no puede prolongarse ni a la derecha ni a la izquierda es completa (no prolongable) ([L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4)).

## Respuesta detallada

### Definiciones

> **Definición 2.6.1**
>
> Diremos que una solución $`\varphi(t)`$ es **prolongable a la derecha más allá del punto $`b`$** si $`\exists\,\psi(t)`$ es una solución en un intervalo $`(a,b_1)`$, $`b_1>b`$, tal que
> ```math
> \varphi(t)=\psi(t)\qquad\forall t\in(a,b).
> ```
> La función $`\psi(t)`$ se llama **prolongación** de $`\varphi(t)`$ más allá del punto $`b`$. ([L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9))
>
> *Bloque de: [Prolongación de una solución](<../Conceptos/Prolongación de una solución.md#def>)*

> **Definición 2.6.2**
>
> Una solución $`\varphi(t)`$ de un sistema normal en $`(a,b)`$ se llama solución **completa (no prolongable)** si $`\varphi(t)`$ no puede prolongarse ni a la derecha más allá de $`b`$ ni a la izquierda más allá de $`a`$. ([L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4))
>
> *Bloque de: [Solución completa](<../Conceptos/Solución completa.md#def>)*

### Ejemplo

> [!TIP]
> **Observación (pizarra): cuándo una solución no puede prolongarse**
>
> Una solución no puede prolongarse si
> 1. $`(b,\varphi(b))`$ cae en la frontera del dominio;
> 2. no $`\exists`$ el límite $`\lim\limits_{t\to b-0}\varphi(t)`$ (figura: la curva oscila cada vez más rápido al acercarse a $`t=b`$).
>
> ([L10, diap. 14](../Fuentes/Texto/Lec10-es.md#s14))
>
> *Bloque de: [Condiciones necesarias y suficientes para prolongar una solución](<../Conceptos/Condiciones necesarias y suficientes para prolongar una solución.md#remark>)*

## Esquema de la respuesta (qué decir, por orden)

1. Las condiciones sobre el sistema.
2. La definición de prolongación a la derecha más allá de $`b`$ (y a la izquierda, análogamente).
3. Solución completa.
4. Cuándo no es posible prolongar (la observación tras el teorema 2.6.1).

## Qué más pueden preguntar

- El criterio de prolongabilidad — Q36 ([L10, diap. 10](../Fuentes/Texto/Lec10-es.md#s10)).
- Existencia de una solución completa — Q37 ([L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4)).

## Errores típicos

- Una prolongación es una solución en un intervalo mayor que coincide con $`\varphi`$ en todo $`(a,b)`$ ([L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9)).

## Preguntas relacionadas

- [Q36 Condiciones para prolongar una solución más allá de un punto](<Q36 Condiciones para prolongar una solución más allá de un punto.md>) — Condiciones necesarias y suficientes para prolongar una solución más allá de un punto.
- [Q37 Teorema de existencia de una solución completa](<Q37 Teorema de existencia de una solución completa.md>) — Teorema de existencia de una solución completa.
- [Q38 Teorema de la solución completa y un compacto](<Q38 Teorema de la solución completa y un compacto.md>) — Teorema de la solución completa y un compacto.

## Tarjetas

#flashcards/ode

- **¿Cuándo es prolongable una solución a la derecha más allá de $`b`$?** — Si existe una solución $`\psi`$ en $`(a,b_1)`$, $`b_1>b`$, con $`\psi=\varphi`$ en $`(a,b)`$ ([L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9))
- **¿Solución completa?** — Una solución en $`(a,b)`$ que no puede prolongarse ni a la derecha más allá de $`b`$ ni a la izquierda más allá de $`a`$ ([L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4))

## Fuentes

- [L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9) · [transcripción Lec10, diapositiva 9](../Fuentes/Texto/Lec10-es.md#s9)
- [L10, diap. 10](../Fuentes/Texto/Lec10-es.md#s10) · [transcripción Lec10, diapositiva 10](../Fuentes/Texto/Lec10-es.md#s10)
- [L10, diap. 14](../Fuentes/Texto/Lec10-es.md#s14) · [transcripción Lec10, diapositiva 14](../Fuentes/Texto/Lec10-es.md#s14)
- [L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4) · [transcripción Lec11a, diapositiva 4](../Fuentes/Texto/Lec11a-es.md#s4)

Notas: [Prolongación de una solución](<../Conceptos/Prolongación de una solución.md>), [Solución completa](<../Conceptos/Solución completa.md>), [Condiciones necesarias y suficientes para prolongar una solución](<../Conceptos/Condiciones necesarias y suficientes para prolongar una solución.md>)
