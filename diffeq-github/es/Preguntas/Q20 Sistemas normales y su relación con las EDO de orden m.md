---
id: Q20
type: exam-question
number: 20
original: Нормальные системы. Основные определения. Связь между ОДУ порядка m и нормальной системой.
status: draft
confidence: high
time_to_answer: 6 min
tags:
- exam
- ode/normal-systems
---
# Q20. Sistemas normales. Definiciones básicas. Relación entre una EDO de orden m y un sistema normal.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q20 Sistemas normales y su relación con las EDO de orden m.md`](<../../../diffeq/es/Preguntas/Q20 Sistemas normales y su relación con las EDO de orden m.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> ED de orden $`m`$: $`\frac{d^mx}{dt^m}=f(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}})`$; sistema normal (2.1.1): $`\frac{dx_i}{dt}=f_i(t,x_1,\dots,x_m)`$, $`i=1,\dots,m`$, $`f_i:G\to\mathbb{R}`$, $`G\subset\mathbb{R}^{m+1}`$ ([L6, diap. 5](../Fuentes/Texto/Lec06-es.md#s5)); una solución en $`(a,b)`$ es un conjunto de $`x_i(t)`$ derivables con $`(t,x(t))\in G`$ que satisfacen el sistema ([L6, diap. 6](../Fuentes/Texto/Lec06-es.md#s6)). Proposición 2.1.1: una ED de orden $`m`$ se reduce al sistema $`y_1'=y_2,\dots,y_{m-1}'=y_m`$, $`y_m'=f(t,y_1,\dots,y_m)`$ para $`y_1=x,\dots,y_m=x^{(m-1)}`$ ([L6, diap. 7](../Fuentes/Texto/Lec06-es.md#s7), [diap. 8](../Fuentes/Texto/Lec06-es.md#s8)).

## Respuesta detallada

### Definiciones

> **Definición 2.1.1**
>
> Llamaremos ED de orden $`m`$ a una expresión
> ```math
> \frac{d^mx}{dt^m}=f\Bigl(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}}\Bigr).
> ```
> ([L6, diap. 5](../Fuentes/Texto/Lec06-es.md#s5))
>
> *Bloque de: [EDO de orden m](<../Conceptos/EDO de orden m.md#def>)*

> **Definición 2.1.2**
>
> Llamaremos sistema normal de ED de orden
> ```math
> \begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m),\\ \dots\dots\dots\qquad\dots\dots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m),\end{cases}\qquad(2.1.1)
> ```
> donde $`G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}`$, y $`f_1,f_2,\dots,f_m:G\to\mathbb{R}`$. ([L6, diap. 5](../Fuentes/Texto/Lec06-es.md#s5))
>
> *Bloque de: [Sistema normal](<../Conceptos/Sistema normal.md#def>)*

> **Definición 2.1.3 (por componentes)**
>
> Se llama solución del sistema normal (2.1.1) en $`(a,b)`$ a una colección de funciones $`x_1(t),\dots,x_m(t)`$ tales que
> 1. $`x_1(t),\dots,x_m(t)`$ son derivables;
> 2. $`(t,x_1(t),\dots,x_m(t))\in G`$, $`\forall t\in(a,b)`$;
> 3. $`\dfrac{dx_i}{dt}=f_i(t,x_1(t),\dots,x_m(t))`$, $`\forall t\in(a,b)`$, $`\forall i=1,\dots,m`$.
>
> ([L6, diap. 6](../Fuentes/Texto/Lec06-es.md#s6))
>
> *Bloque de: [Solución de un sistema normal](<../Conceptos/Solución de un sistema normal.md#def>)*

### Teorema

> **Proposición 2.1.1**
>
> Toda ED de orden $`m`$ se reduce a un sistema normal de ED de forma especial. ([L6, diap. 7](../Fuentes/Texto/Lec06-es.md#s7))
>
> *Bloque de: [Reducción de una EDO de orden m a un sistema normal](<../Conceptos/Reducción de una EDO de orden m a un sistema normal.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

Consideremos el sistema normal de ED de la forma siguiente:
```math
\begin{cases}\dfrac{dy_1}{dt}=y_2\\ \dfrac{dy_2}{dt}=y_3\\ \dots\dots\dots\\ \dfrac{dy_{m-1}}{dt}=y_m\\ \dfrac{dy_m}{dt}=f(t,y_1,y_2,\dots,y_m)\end{cases}
\quad\Longleftrightarrow\quad
\frac{d^mx}{dt^m}=f\Bigl(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}}\Bigr)
```
(en la última ecuación la pizarra tiene $`f(t,y_1,y_2,\dots,y_{m-1})`$ ⟦T-L06P08⟧).

Sea $`x(t)`$ una solución de la ED de orden $`m`$ $`\Downarrow`$
```math
\begin{cases}y_1(t)=x(t)\\ y_2(t)=\dfrac{dx}{dt}\\ \dots\dots\dots\\ y_m(t)=\dfrac{d^{m-1}x}{dt^{m-1}}\end{cases}
```
— una solución del sistema. ∎ ([L6, diap. 8](../Fuentes/Texto/Lec06-es.md#s8))

*Bloque de: [Reducción de una EDO de orden m a un sistema normal](<../Conceptos/Reducción de una EDO de orden m a un sistema normal.md#proof>)*

</details>

> [!IMPORTANT]
> **La implicación recíproca en la proposición 2.1.1**
>
> En la pizarra pone «⇔», pero solo se desarrolla que una solución de la ecuación da una solución del sistema ([L6, diap. 8](../Fuentes/Texto/Lec06-es.md#s8)).

## Esquema de la respuesta (qué decir, por orden)

1. La definición de ED de orden $`m`$.
2. La definición de sistema normal y de su solución.
3. Proposición 2.1.1: el cambio $`y_k=x^{(k-1)}`$.
4. El sistema de forma especial y la comprobación de que la colección $`y_k`$ es solución.

## Qué más pueden preguntar

- Interpretación mecánica — Q21 ([L6, diap. 9](../Fuentes/Texto/Lec06-es.md#s9)).
- La misma reducción para una EDL-$`n`$ en la demostración del teorema 3.1.1 ([L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9)).

## Errores típicos

- En la última ecuación la pizarra tiene $`f(t,y_1,\dots,y_{m-1})`$; lo correcto es $`f(t,y_1,\dots,y_m)`$ ⟦T-L06P08⟧ ([L6, diap. 8](../Fuentes/Texto/Lec06-es.md#s8)).
- En la definición 2.1.2 falta una palabra tras «de orden»: es una errata de la diapositiva, no un concepto especial ([L6, diap. 5](../Fuentes/Texto/Lec06-es.md#s5)).

## Preguntas relacionadas

- [Q21 Interpretación mecánica de un sistema normal](<Q21 Interpretación mecánica de un sistema normal.md>) — Interpretación mecánica de un sistema normal.
- [Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales](<Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales.md>) — Forma vectorial de un sistema normal. Normas vectoriales y matriciales. Continuidad, derivabilidad e integrabilidad de funciones vectoriales.
- [Q40 Teorema de existencia y unicidad para EDL-n](<Q40 Teorema de existencia y unicidad para EDL-n.md>) — Teorema de existencia y unicidad para una EDL-n.

## Tarjetas

#flashcards/ode

- **¿Cómo se reduce una ED de orden $`m`$ a un sistema normal?** — $`y_1=x,\ y_2=x',\dots,y_m=x^{(m-1)}`$: $`y_k'=y_{k+1}`$, $`y_m'=f(t,y_1,\dots,y_m)`$ ([L6, diap. 8](../Fuentes/Texto/Lec06-es.md#s8))
- **¿Qué es una solución de un sistema normal en $`(a,b)`$?** — $`x_1(t),\dots,x_m(t)`$ derivables, $`(t,x(t))\in G`$ y $`\frac{dx_i}{dt}=f_i(t,x(t))`$ ([L6, diap. 6](../Fuentes/Texto/Lec06-es.md#s6))

## Fuentes

- [L6, diap. 5](../Fuentes/Texto/Lec06-es.md#s5) · [transcripción Lec06, diapositiva 5](../Fuentes/Texto/Lec06-es.md#s5)
- [L6, diap. 6](../Fuentes/Texto/Lec06-es.md#s6) · [transcripción Lec06, diapositiva 6](../Fuentes/Texto/Lec06-es.md#s6)
- [L6, diap. 7](../Fuentes/Texto/Lec06-es.md#s7) · [transcripción Lec06, diapositiva 7](../Fuentes/Texto/Lec06-es.md#s7)
- [L6, diap. 8](../Fuentes/Texto/Lec06-es.md#s8) · [transcripción Lec06, diapositiva 8](../Fuentes/Texto/Lec06-es.md#s8)
- [L6, diap. 9](../Fuentes/Texto/Lec06-es.md#s9) · [transcripción Lec06, diapositiva 9](../Fuentes/Texto/Lec06-es.md#s9)
- [L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9) · [transcripción Lec11b, diapositiva 9](../Fuentes/Texto/Lec11b-es.md#s9)

Notas: [EDO de orden m](<../Conceptos/EDO de orden m.md>), [Sistema normal](<../Conceptos/Sistema normal.md>), [Solución de un sistema normal](<../Conceptos/Solución de un sistema normal.md>), [Reducción de una EDO de orden m a un sistema normal](<../Conceptos/Reducción de una EDO de orden m a un sistema normal.md>)
