---
id: Q12
type: exam-question
number: 12
original: Линейное уравнение первого порядка.
status: draft
confidence: high
time_to_answer: 7 min
tags:
- exam
- ode/first-order-methods
---
# Q12. Ecuación lineal de primer orden.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q12 Ecuación lineal de primer orden.md`](<../../../diffeq/es/Preguntas/Q12 Ecuación lineal de primer orden.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> La ecuación lineal $`y'=p(x)y+q(x)`$, $`p,q\in C(a,b)`$, $`G=(a,b)\times\mathbb{R}`$; la solución general es $`y=e^{\int p\,dx}\bigl(C+\int e^{-\int p\,dx}q\,dx\bigr)`$ y la solución del problema de Cauchy es $`y=e^{\int_{x_0}^xp(t)dt}\bigl(y_0+\int_{x_0}^xe^{-\int_{x_0}^sp(t)dt}q(s)ds\bigr)`$ ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4)). La fórmula de la solución general se deduce con la sustitución $`y=u\cdot v`$: $`v`$ se elige a partir de $`v'-pv=0`$ y luego $`u'v=q`$ ([L4, diap. 5](../Fuentes/Texto/Lec04-es.md#s5), [diap. 6](../Fuentes/Texto/Lec04-es.md#s6)).

## Respuesta detallada

### Definiciones

> **Ecuación lineal (según la diapositiva)**
>
> ```math
> G=(a,b)\times\mathbb{R},\qquad p,q\in C(a,b),\qquad \boxed{y'=p(x)y+q(x)}
> ```
> (en la figura $`G`$ es la franja vertical $`a<x<b`$). ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4))
>
> *Bloque de: [Ecuación lineal de primer orden](<../Conceptos/Ecuación lineal de primer orden.md#def>)*

### Teorema

> **Fórmulas de la solución (según la diapositiva)**
>
> La solución general de la ecuación lineal viene dada por la fórmula
> ```math
> y=e^{\int p(x)dx}\Bigl(C+\int e^{-\int p(x)dx}q(x)dx\Bigr).
> ```
> La solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ para la ecuación lineal viene dada por la fórmula
> ```math
> y=e^{\int_{x_0}^{x}p(t)dt}\Bigl(y_0+\int_{x_0}^{x}e^{-\int_{x_0}^{s}p(t)dt}q(s)ds\Bigr).
> ```
> ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4))
>
> *Bloque de: [Ecuación lineal de primer orden](<../Conceptos/Ecuación lineal de primer orden.md#thm>)*

### Método

> [!TIP]
> **Algoritmo (pizarras)**
>
> 1. $`y'=p(x)y+q(x)`$; hagamos $`y(x)=u(x)\cdot v(x)`$:
> ```math
> u'\cdot v+v'\cdot u=p(x)uv+q(x)\quad\Rightarrow\quad u'v+u\,(v'-p\cdot v)=q.
> ```
> 2. Elegimos $`v`$ de modo que $`v'-pv=0`$:
> ```math
> v'-pv=\frac{dv}{dx}-p\cdot v=0\ \Rightarrow\ \frac{dv}{v}=p(x)dx\ \Rightarrow\ \ln|v|=\int p(x)dx+C\qquad(*)
> ```
> Nos basta con una función $`v`$ así. Por eso hacemos $`C=0`$ en $`(*)`$ $`\Rightarrow`$ $`\boxed{v(x)=e^{\int p(x)dx}}`$ $`\Rightarrow`$ $`u'\cdot v=q(x)`$, y la función $`v`$ ya la conocemos. ([L4, diap. 5](../Fuentes/Texto/Lec04-es.md#s5))
> 3. $`\dfrac{du}{dx}\cdot v=q(x)`$ $`\Rightarrow`$ $`du=v^{-1}(x)\cdot q(x)dx`$ $`\Rightarrow`$ $`\boxed{u(x)=\displaystyle\int\frac{q(x)}{v(x)}dx+C}`$.
> 4. Así, $`y=u\cdot v`$, $`v(x)=e^{\int p(x)dx}`$ $`\Rightarrow`$ $`\dfrac{1}{v(x)}=e^{-\int p(x)dx}`$, $`u(x)=\displaystyle\int e^{-\int p(x)dx}\cdot q(x)dx+C`$
> ```math
> \Rightarrow\quad\boxed{y=e^{\int p(x)dx}\cdot\Bigl[C+\int e^{-\int p(x)dx}\cdot q(x)dx\Bigr]}
> ```
> ([L4, diap. 6](../Fuentes/Texto/Lec04-es.md#s6))
>
> *Bloque de: [Resolución de la ecuación lineal de primer orden](<../Conceptos/Resolución de la ecuación lineal de primer orden.md#algo>)*

> [!IMPORTANT]
> **La fórmula del problema de Cauchy sin deducción**
>
> En las pizarras solo se deduce la fórmula de la solución general; la del problema de Cauchy se da sin deducción ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4)).

## Esquema de la respuesta (qué decir, por orden)

1. La forma de la ecuación; $`G`$ es una franja vertical.
2. La sustitución $`y=uv`$ y la elección $`v=e^{\int p\,dx}`$ (la constante $`C=0`$).
3. Cálculo de $`u=\int q/v\,dx+C`$.
4. La fórmula final de la solución general; la fórmula del problema de Cauchy.

## Qué más pueden preguntar

- La misma fórmula se obtiene por el método de Lagrange para sistemas con $`n=1`$ ([L15, diap. 27](../Fuentes/Texto/Lec15-es.md#s27)).
- Por qué basta con una función $`v`$ ($`C=0`$ en $`(*)`$) ([L4, diap. 5](../Fuentes/Texto/Lec04-es.md#s5)).

## Errores típicos

- En la integral interior de la fórmula del problema de Cauchy el límite superior es $`s`$ ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4)).
- Las pizarras no dan nombre al método: es la sustitución $`y=u\cdot v`$ ([L4, diap. 5](../Fuentes/Texto/Lec04-es.md#s5)).

## Preguntas relacionadas

- [Q09 Ecuaciones de variables separables](<Q09 Ecuaciones de variables separables.md>) — Ecuaciones de variables separables.
- [Q60 Justificación del método de Lagrange para sistemas lineales](<Q60 Justificación del método de Lagrange para sistemas lineales.md>) — Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).

## Tarjetas

#flashcards/ode

- **¿Solución general de la ecuación $`y'=p(x)y+q(x)`$?** — $`y=e^{\int p\,dx}\bigl(C+\int e^{-\int p\,dx}q\,dx\bigr)`$ ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4))
- **¿Cómo se elige $`v`$ en la sustitución $`y=uv`$?** — A partir de $`v'-pv=0`$ con $`C=0`$: $`v=e^{\int p(x)dx}`$ ([L4, diap. 5](../Fuentes/Texto/Lec04-es.md#s5))

## Fuentes

- [L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4) · [transcripción Lec04, diapositiva 4](../Fuentes/Texto/Lec04-es.md#s4)
- [L4, diap. 5](../Fuentes/Texto/Lec04-es.md#s5) · [transcripción Lec04, diapositiva 5](../Fuentes/Texto/Lec04-es.md#s5)
- [L4, diap. 6](../Fuentes/Texto/Lec04-es.md#s6) · [transcripción Lec04, diapositiva 6](../Fuentes/Texto/Lec04-es.md#s6)
- [L15, diap. 27](../Fuentes/Texto/Lec15-es.md#s27) · [transcripción Lec15, diapositiva 27](../Fuentes/Texto/Lec15-es.md#s27)

Notas: [Ecuación lineal de primer orden](<../Conceptos/Ecuación lineal de primer orden.md>), [Resolución de la ecuación lineal de primer orden](<../Conceptos/Resolución de la ecuación lineal de primer orden.md>)
