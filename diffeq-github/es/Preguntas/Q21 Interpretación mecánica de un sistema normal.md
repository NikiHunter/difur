---
id: Q21
type: exam-question
number: 21
original: Механическая интерпретация нормальной системы.
status: draft
confidence: high
time_to_answer: 2 min
tags:
- exam
- ode/normal-systems
---
# Q21. Interpretación mecánica de un sistema normal.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q21 Interpretación mecánica de un sistema normal.md`](<../../../diffeq/es/Preguntas/Q21 Interpretación mecánica de un sistema normal.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Si un objeto mecánico se describe con funciones $`x_1(t),\dots,x_m(t)`$ (por ejemplo, las coordenadas de un punto material en $`\mathbb{R}^m`$), las ecuaciones $`\frac{dx_i}{dt}=f_i(t,x_1,\dots,x_m)`$ dan la dependencia de las componentes de la velocidad del objeto respecto del tiempo $`t`$ y del estado del sistema $`x_1(t),\dots,x_m(t)`$ ([L6, diap. 9](../Fuentes/Texto/Lec06-es.md#s9)).

## Respuesta detallada

### Definiciones

> **Definición 2.1.2**
>
> Llamaremos sistema normal de ED de orden
> ```math
> \begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m),\\ \dots\dots\dots\qquad\dots\dots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m),\end{cases}\qquad(2.1.1)
> ```
> donde $`G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}`$, y $`f_1,f_2,\dots,f_m:G\to\mathbb{R}`$. ([L6, diap. 5](../Fuentes/Texto/Lec06-es.md#s5))
>
> *Bloque de: [Sistema normal](<../Conceptos/Sistema normal.md#def>)*

> [!TIP]
> **Interpretación mecánica (diapositiva)**
>
> Sea un objeto mecánico descrito por las funciones $`x_1(t),\dots,x_m(t)`$ (por ejemplo, las coordenadas de un punto material en $`\mathbb{R}^m`$).
> ```math
> \frac{dx_i}{dt}=f_i(t,x_1,\dots,x_m),\qquad i=1,\dots,m
> ```
> — la dependencia de las componentes de la velocidad del objeto respecto del tiempo $`t`$ y del estado del sistema $`x_1(t),\dots,x_m(t)`$. ([L6, diap. 9](../Fuentes/Texto/Lec06-es.md#s9))
>
> *Bloque de: [Interpretación mecánica de un sistema normal](<../Conceptos/Interpretación mecánica de un sistema normal.md#def>)*

### Ejemplo

> **Ejemplo de la diapositiva**
>
> $`m\dfrac{d^2y}{dt^2}=F(t,y,y')`$ es una EDO de segundo orden (segunda ley de Newton, $`m\vec a=\vec F`$). ([L1, diap. 6](../Fuentes/Texto/Lec01-es.md#s6))
>
> *Bloque de: [Ecuación diferencial ordinaria](<../Conceptos/Ecuación diferencial ordinaria.md#example>)*

## Esquema de la respuesta (qué decir, por orden)

1. El estado del objeto es la colección $`x_1(t),\dots,x_m(t)`$.
2. El primer miembro: las componentes de la velocidad.
3. El segundo miembro: la dependencia de la velocidad respecto del tiempo y del estado.

## Qué más pueden preguntar

- La forma vectorial $`\frac{dx}{dt}=f(t,x)`$ — Q22 ([L6, diap. 14](../Fuentes/Texto/Lec06-es.md#s14)).
- La definición de sistema normal — Q20 ([L6, diap. 5](../Fuentes/Texto/Lec06-es.md#s5)).

## Errores típicos

- La diapositiva interpreta precisamente las componentes de la **velocidad**, no de la aceleración ([L6, diap. 9](../Fuentes/Texto/Lec06-es.md#s9)).

## Preguntas relacionadas

- [Q20 Sistemas normales y su relación con las EDO de orden m](<Q20 Sistemas normales y su relación con las EDO de orden m.md>) — Sistemas normales. Definiciones básicas. Relación entre una EDO de orden m y un sistema normal.
- [Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales](<Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales.md>) — Forma vectorial de un sistema normal. Normas vectoriales y matriciales. Continuidad, derivabilidad e integrabilidad de funciones vectoriales.

## Tarjetas

#flashcards/ode

- **¿Sentido mecánico de un sistema normal?** — $`\frac{dx_i}{dt}=f_i(t,x)`$ es la dependencia de las componentes de la velocidad del objeto respecto del tiempo y del estado $`x_1,\dots,x_m`$ ([L6, diap. 9](../Fuentes/Texto/Lec06-es.md#s9))

## Fuentes

- [L1, diap. 6](../Fuentes/Texto/Lec01-es.md#s6) · [transcripción Lec01, diapositiva 6](../Fuentes/Texto/Lec01-es.md#s6)
- [L6, diap. 5](../Fuentes/Texto/Lec06-es.md#s5) · [transcripción Lec06, diapositiva 5](../Fuentes/Texto/Lec06-es.md#s5)
- [L6, diap. 9](../Fuentes/Texto/Lec06-es.md#s9) · [transcripción Lec06, diapositiva 9](../Fuentes/Texto/Lec06-es.md#s9)
- [L6, diap. 14](../Fuentes/Texto/Lec06-es.md#s14) · [transcripción Lec06, diapositiva 14](../Fuentes/Texto/Lec06-es.md#s14)

Notas: [Sistema normal](<../Conceptos/Sistema normal.md>), [Interpretación mecánica de un sistema normal](<../Conceptos/Interpretación mecánica de un sistema normal.md>), [Ecuación diferencial ordinaria](<../Conceptos/Ecuación diferencial ordinaria.md>)
