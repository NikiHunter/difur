---
id: Q37
type: exam-question
number: 37
original: Теорема о существовании полного решения.
status: draft
confidence: medium
time_to_answer: 5 min
tags:
- exam
- ode/extension
---
# Q37. Teorema de existencia de una solución completa.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q37 Teorema de existencia de una solución completa.md`](<../../../diffeq/es/Preguntas/Q37 Teorema de existencia de una solución completa.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 2.6.2: para todo $`(t_0,x_0)\in G`$ existe una única solución completa del problema de Cauchy ([L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4)). Existencia: por el teorema de Picard hay una solución en $`[t_0-h,t_0+h]`$; la prolongamos a la derecha y a la izquierda mientras sea posible ([L11a, diap. 5](../Fuentes/Texto/Lec11a-es.md#s5)). Unicidad: si $`\tilde b>b`$, por la unicidad $`\tilde\varphi=\varphi`$ en $`[t_0,b)`$, y $`\tilde\varphi`$ prolonga la $`\varphi`$ completa: contradicción; luego $`\tilde b=b`$ y $`\tilde\varphi=\varphi`$ ([L11a, diap. 6](../Fuentes/Texto/Lec11a-es.md#s6)).

## Respuesta detallada

### Definiciones

> **Definición 2.6.2**
>
> Una solución $`\varphi(t)`$ de un sistema normal en $`(a,b)`$ se llama solución **completa (no prolongable)** si $`\varphi(t)`$ no puede prolongarse ni a la derecha más allá de $`b`$ ni a la izquierda más allá de $`a`$. ([L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4))
>
> *Bloque de: [Solución completa](<../Conceptos/Solución completa.md#def>)*

### Teorema

> **Teorema 2.6.2**
>
> Para todo punto $`(t_0,x_0)\in G`$ existe una única solución completa del problema de Cauchy con datos iniciales $`(t_0,x_0)`$. ([L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4))
>
> *Bloque de: [Teorema de existencia de una solución completa](<../Conceptos/Teorema de existencia de una solución completa.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

Consideremos un punto arbitrario $`(t_0,x_0)\in G`$ $`\Rightarrow`$ por el [teorema de Picard](<../Conceptos/Teorema de Picard.md>) en $`[t_0-h,t_0+h]`$ $`\exists`$ una solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$. Prolonguemos esta solución a la derecha y a la izquierda mientras sea posible $`\Rightarrow`$ una solución completa $`\exists`$.

Demostremos ahora la unicidad (por reducción al absurdo). Sea $`\varphi(t)`$ una solución completa en $`(a,b)\ni t_0`$, $`\varphi(t_0)=x_0`$; $`\tilde\varphi(t)`$ una solución completa en $`(\tilde a,\tilde b)\ni t_0`$, $`\tilde\varphi(t_0)=x_0`$. Supongamos que $`\tilde b>b`$ (esquema: $`t_0<b<\tilde b`$). ([L11a, diap. 5](../Fuentes/Texto/Lec11a-es.md#s5))

Ambas soluciones $`\varphi`$ y $`\tilde\varphi`$ están definidas en $`[t_0,b)`$; $`G`$ es un dominio de unicidad $`\Rightarrow`$ $`\varphi=\tilde\varphi`$ en $`[t_0,b)`$ $`\Rightarrow`$ $`\tilde\varphi`$ es una prolongación de $`\varphi`$ a la derecha más allá del punto $`b`$. ¡Pero $`\varphi`$ es una solución completa! $`\Rightarrow`$ $`\tilde b=b`$ $`\Rightarrow`$ $`\tilde\varphi=\varphi`$, $`t\in[t_0,b)`$, pues $`G`$ es un dominio de unicidad. La prolongación a la izquierda es análoga. ∎ ([L11a, diap. 6](../Fuentes/Texto/Lec11a-es.md#s6))

*Bloque de: [Teorema de existencia de una solución completa](<../Conceptos/Teorema de existencia de una solución completa.md#proof>)*

</details>

> [!IMPORTANT]
> **El proceso de prolongación**
>
> El paso «prolonguemos esta solución a la derecha y a la izquierda mientras sea posible» no se justifica; las condiciones sobre $`f`$ no se repiten en el enunciado ([L11a, diap. 5](../Fuentes/Texto/Lec11a-es.md#s5)).

## Esquema de la respuesta (qué decir, por orden)

1. La definición de solución completa.
2. El enunciado del teorema 2.6.2.
3. Existencia: Picard + prolongación.
4. Unicidad por reducción al absurdo: $`\tilde b>b`$ ⇒ una prolongación de una solución completa.

## Qué más pueden preguntar

- Solución completa y compacto — Q38 ([L11a, diap. 7](../Fuentes/Texto/Lec11a-es.md#s7)).
- El teorema de unicidad 2.5.1 ([L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4)).

## Errores típicos

- La unicidad se apoya en que $`G`$ es un dominio de unicidad ([L11a, diap. 6](../Fuentes/Texto/Lec11a-es.md#s6)).

## Preguntas relacionadas

- [Q35 Prolongación de soluciones](<Q35 Prolongación de soluciones.md>) — Prolongación de soluciones.
- [Q36 Condiciones para prolongar una solución más allá de un punto](<Q36 Condiciones para prolongar una solución más allá de un punto.md>) — Condiciones necesarias y suficientes para prolongar una solución más allá de un punto.
- [Q38 Teorema de la solución completa y un compacto](<Q38 Teorema de la solución completa y un compacto.md>) — Teorema de la solución completa y un compacto.

## Tarjetas

#flashcards/ode

- **¿Teorema 2.6.2?** — Para todo $`(t_0,x_0)\in G`$ existe una única solución completa del problema de Cauchy ([L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4))

## Fuentes

- [L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4) · [transcripción Lec10, diapositiva 4](../Fuentes/Texto/Lec10-es.md#s4)
- [L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4) · [transcripción Lec11a, diapositiva 4](../Fuentes/Texto/Lec11a-es.md#s4)
- [L11a, diap. 5](../Fuentes/Texto/Lec11a-es.md#s5) · [transcripción Lec11a, diapositiva 5](../Fuentes/Texto/Lec11a-es.md#s5)
- [L11a, diap. 6](../Fuentes/Texto/Lec11a-es.md#s6) · [transcripción Lec11a, diapositiva 6](../Fuentes/Texto/Lec11a-es.md#s6)
- [L11a, diap. 7](../Fuentes/Texto/Lec11a-es.md#s7) · [transcripción Lec11a, diapositiva 7](../Fuentes/Texto/Lec11a-es.md#s7)

Notas: [Solución completa](<../Conceptos/Solución completa.md>), [Teorema de existencia de una solución completa](<../Conceptos/Teorema de existencia de una solución completa.md>)
