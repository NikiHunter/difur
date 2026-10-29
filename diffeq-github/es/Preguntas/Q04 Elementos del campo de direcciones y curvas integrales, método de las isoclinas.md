---
id: Q04
type: exam-question
number: 4
original: Утверждение об элементах поля направлений и интегральных кривых. Метод изоклин.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/first-order
---
# Q04. El enunciado sobre los elementos del campo de direcciones y las curvas integrales. El método de las isoclinas.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q04 Elementos del campo de direcciones y curvas integrales, método de las isoclinas.md`](<../../../diffeq/es/Preguntas/Q04 Elementos del campo de direcciones y curvas integrales, método de las isoclinas.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 1.1.3: una curva suave $`y=\varphi(x)`$ es una curva integral $`\Leftrightarrow`$ para todo $`x`$ es tangente al elemento del campo de direcciones en el punto $`(x,\varphi(x))`$; la necesidad se sigue de la construcción del campo, la suficiencia de $`\varphi'(x)=\operatorname{tg}\alpha=f(x,\varphi(x))`$ ([L2, diap. 4](../Fuentes/Texto/Lec02-es.md#s4)). Una isoclina es una curva en todos cuyos puntos la dirección del campo es la misma; su ecuación es $`f(x,y)=c`$; las isoclinas se usan para construir aproximadamente las curvas integrales ([L2, diap. 5](../Fuentes/Texto/Lec02-es.md#s5)).

## Respuesta detallada

### Definiciones

> **Definición 1.1.8**
>
> Una curva en todos cuyos puntos la dirección del campo es la misma se llama **isoclina**. ([L2, diap. 5](../Fuentes/Texto/Lec02-es.md#s5))
>
> *Bloque de: [Método de las isoclinas](<../Conceptos/Método de las isoclinas.md#def>)*

### Teorema

> **Teorema 1.1.3**
>
> Una curva suave $`y=\varphi(x)`$ es una curva integral
> ```math
> \Updownarrow
> ```
> $`\forall x`$ la curva es tangente al elemento del campo de direcciones en el punto $`(x,\varphi(x))`$. ([L2, diap. 4](../Fuentes/Texto/Lec02-es.md#s4))
>
> *Bloque de: [Teorema de los elementos del campo de direcciones y las curvas integrales](<../Conceptos/Teorema de los elementos del campo de direcciones y las curvas integrales.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (manuscrita en la diapositiva)</b></summary>

(N) Se sigue de la construcción del campo de direcciones.

(S) Consideremos $`x`$: $`\varphi'(x)=\operatorname{tg}\alpha=f(x,\varphi(x))`$, es decir, $`\boxed{\varphi'=f(x,\varphi(x))}`$. ∎ ([L2, diap. 4](../Fuentes/Texto/Lec02-es.md#s4))

*Bloque de: [Teorema de los elementos del campo de direcciones y las curvas integrales](<../Conceptos/Teorema de los elementos del campo de direcciones y las curvas integrales.md#proof>)*

</details>

### Método

> [!TIP]
> **Método (según la diapositiva)**
>
> 1. Las isoclinas pueden usarse para construir aproximadamente las curvas integrales.
> 2. La ecuación de una isoclina se obtiene haciendo $`y'=c`$, es decir, $`f(x,y)=c`$.
>
> ([L2, diap. 5](../Fuentes/Texto/Lec02-es.md#s5))
>
> *Bloque de: [Método de las isoclinas](<../Conceptos/Método de las isoclinas.md#algo>)*

## Esquema de la respuesta (qué decir, por orden)

1. Recordar el campo de direcciones.
2. Enunciar el teorema 1.1.3 (⇔).
3. Demostración: (N) por la construcción del campo, (S) $`\varphi'=f(x,\varphi(x))`$.
4. La definición de isoclina y su ecuación $`f(x,y)=c`$.
5. Cómo ayudan las isoclinas a construir curvas integrales.

## Qué más pueden preguntar

- Un ejemplo de campo de direcciones $`y'=x^2/y^2`$ con el cálculo de $`k`$ en puntos ([L1, diap. 18](../Fuentes/Texto/Lec01-es.md#s18)).
- La definición de curva integral ([L1, diap. 9](../Fuentes/Texto/Lec01-es.md#s9)).

## Errores típicos

- No confundir una isoclina (la curva $`f(x,y)=c`$, [L2, diap. 5](../Fuentes/Texto/Lec02-es.md#s5)) con una curva integral (la gráfica de una solución, [L1, diap. 9](../Fuentes/Texto/Lec01-es.md#s9)).
- El teorema 1.1.3 trata de una curva suave de la forma $`y=\varphi(x)`$ ([L2, diap. 4](../Fuentes/Texto/Lec02-es.md#s4)).

## Preguntas relacionadas

- [Q03 Campo de direcciones](<Q03 Campo de direcciones.md>) — Campo de direcciones.
- [Q01 EDO de primer orden, solución, curva integral, problema de Cauchy](<Q01 EDO de primer orden, solución, curva integral, problema de Cauchy.md>) — EDO de primer orden resuelta respecto a la derivada. Concepto de solución. Curva integral, problema de Cauchy.

## Tarjetas

#flashcards/ode

- **¿Teorema 1.1.3 sobre los elementos del campo de direcciones?** — Una $`y=\varphi(x)`$ suave es curva integral ⇔ $`\forall x`$ es tangente al elemento del campo en el punto $`(x,\varphi(x))`$ ([L2, diap. 4](../Fuentes/Texto/Lec02-es.md#s4))
- **¿Qué es una isoclina y cuál es su ecuación?** — Una curva en todos cuyos puntos la dirección del campo es la misma; $`y'=c`$, es decir, $`f(x,y)=c`$ ([L2, diap. 5](../Fuentes/Texto/Lec02-es.md#s5))

## Fuentes

- [L1, diap. 9](../Fuentes/Texto/Lec01-es.md#s9) · [transcripción Lec01, diapositiva 9](../Fuentes/Texto/Lec01-es.md#s9)
- [L1, diap. 18](../Fuentes/Texto/Lec01-es.md#s18) · [transcripción Lec01, diapositiva 18](../Fuentes/Texto/Lec01-es.md#s18)
- [L2, diap. 4](../Fuentes/Texto/Lec02-es.md#s4) · [transcripción Lec02, diapositiva 4](../Fuentes/Texto/Lec02-es.md#s4)
- [L2, diap. 5](../Fuentes/Texto/Lec02-es.md#s5) · [transcripción Lec02, diapositiva 5](../Fuentes/Texto/Lec02-es.md#s5)

Notas: [Método de las isoclinas](<../Conceptos/Método de las isoclinas.md>), [Teorema de los elementos del campo de direcciones y las curvas integrales](<../Conceptos/Teorema de los elementos del campo de direcciones y las curvas integrales.md>)
