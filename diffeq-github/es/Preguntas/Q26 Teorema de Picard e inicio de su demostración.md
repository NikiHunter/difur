---
id: Q26
type: exam-question
number: 26
original: Теорема Пикара и начало ее доказательства.
status: draft
confidence: medium
time_to_answer: 6 min
tags:
- exam
- ode/picard
---
# Q26. Teorema de Picard y comienzo de su demostración.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q26 Teorema de Picard e inicio de su demostración.md`](<../../../diffeq/es/Preguntas/Q26 Teorema de Picard e inicio de su demostración.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema de Picard 2.4.1: si $`f\in C(G)`$ y $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$, entonces para todo $`(t_0,x_0)\in G`$ el problema de Cauchy para el sistema normal $`\frac{dx}{dt}=f(t,x)`$ tiene solución ([L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4)). El problema equivale a una ecuación integral (lema 2.4.1) ([L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5)); construimos el compacto $`R\subset G`$, $`M\ge\max_R|f|`$, $`h=\min\{a,\frac bM\}`$ y trabajamos en $`[t_0,t_0+h]`$ ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)); aproximaciones de Picard: $`\varphi_0\equiv x_0`$, $`\varphi_{m+1}(t)=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds`$ ([L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7)).

## Respuesta detallada

### Definiciones

> **Aproximaciones de Picard (pizarra)**
>
> Construimos la sucesión de aproximaciones de Picard $`\varphi_0(t),\varphi_1(t),\varphi_2(t),\dots,\varphi_m(t),\dots`$:
> ```math
> \varphi_0(t)\equiv x_0,\qquad\varphi_{m+1}(t):=x_0+\int_{t_0}^{t}f(s,\varphi_m(s))ds\qquad\forall m\ge0,\quad\forall t\in[t_0,t_0+h]
> ```
> $`\Rightarrow`$ $`\exists\{\varphi_m(t)\}`$, $`m\ge0`$. ([L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7))
>
> *Bloque de: [Iteraciones de Picard](<../Conceptos/Iteraciones de Picard.md#def>)*

### Teorema

> **Teorema 2.4.1 (de Picard)**
>
> Sean $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$.
>
> Entonces para $`\forall(t_0,x_0)\in G`$ existe una solución del problema de Cauchy para el sistema normal $`\dfrac{dx}{dt}=f(t,x)`$ con datos iniciales $`(t_0,x_0)`$. ([L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4), [L9, diap. 4](../Fuentes/Texto/Lec09-es.md#s4))
>
> *Bloque de: [Teorema de Picard](<../Conceptos/Teorema de Picard.md#thm>)*

> **Lema 2.4.1 (de las ecuaciones integrales equivalentes)**
>
> $`\varphi(t)`$ es solución del problema de Cauchy para el sistema normal $`\dfrac{dx}{dt}=f(t,x)`$ con datos iniciales $`(t_0,x_0)`$
> ```math
> \Leftrightarrow
> ```
> $`\varphi(t)`$ es solución de la ecuación integral
> ```math
> \varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds.
> ```
> Anotación manuscrita: $`f(t,x_1,\dots,x_n)=(f_1,\dots,f_n)^T`$, $`\int_{t_0}^tf\,ds=\bigl(\int_{t_0}^tf_1ds,\dots,\int_{t_0}^tf_nds\bigr)^T`$. ([L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5))
>
> *Bloque de: [Lema de las ecuaciones integrales equivalentes para sistemas](<../Conceptos/Lema de las ecuaciones integrales equivalentes para sistemas.md#thm>)*

### Demostración

<details>
<summary><b>Comienzo de la demostración (pizarras)</b></summary>

Por el [lema 2.4.1](<../Conceptos/Lema de las ecuaciones integrales equivalentes para sistemas.md>) el problema de Cauchy equivale a la ecuación integral $`\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds`$. ([L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5))

$`G`$ es un conjunto abierto $`\Rightarrow`$ $`\exists\,a,b>0`$: $`R=\{(t,x):|t-t_0|\le a,\ |x-x_0|\le b\}\subset G`$. Por construcción $`R`$ es cerrado y acotado $`\Rightarrow`$ $`R`$ es compacto. $`f\in C(G)`$ (por hipótesis) $`\Rightarrow`$ $`\exists M>0`$: $`\max\limits_{(t,x)\in R}|f(t,x)|\le M`$
```math
\Downarrow\qquad\exists h:=\min\Bigl\{a,\frac bM\Bigr\}\ \Rightarrow\ [t_0-h,t_0+h]\ \text{es un intervalo de Peano.}
```
Más exactamente, trabajaremos con $`[t_0,t_0+h]`$. ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6))

Construimos la sucesión de [aproximaciones de Picard](<../Conceptos/Iteraciones de Picard.md>) $`\varphi_0(t),\varphi_1(t),\dots`$: $`\varphi_0(t)\equiv x_0`$, $`\varphi_{m+1}(t):=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds`$. ([L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7))

*Bloque de: [Teorema de Picard](<../Conceptos/Teorema de Picard.md#proof-start>)*

</details>

<details>
<summary><b>Esquema de los pasos siguientes</b></summary>

1. [Lema 2.4.2](<../Conceptos/Lema de las propiedades de las iteraciones de Picard.md>): todas las $`\varphi_m`$ están definidas y son continuas en $`[t_0,t_0+h]`$, y $`(t,\varphi_m(t))\in R`$. ([L8, diap. 8](../Fuentes/Texto/Lec08-es.md#s8))
2. [Lema 2.4.3](<../Conceptos/Lema de la estimación de las iteraciones de Picard.md>): $`|\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\dfrac ML\dfrac{[L(t-t_0)]^{m+1}}{(m+1)!}`$. ([L8, diap. 11](../Fuentes/Texto/Lec08-es.md#s11))
3. [Lema 2.4.4](<../Conceptos/Lema de la convergencia uniforme de las iteraciones de Picard.md>): $`\varphi_m(t)\rightrightarrows\varphi(t)`$ en $`[t_0,t_0+h]`$. ([L9, diap. 5](../Fuentes/Texto/Lec09-es.md#s5))
4. [Lema 2.4.5](<../Conceptos/Lema del límite de las iteraciones de Picard.md>): $`\varphi(t)`$ es solución de la ecuación integral. «¡Y el teorema de Picard queda demostrado!» ([L9, diap. 8](../Fuentes/Texto/Lec09-es.md#s8), [diap. 10](../Fuentes/Texto/Lec09-es.md#s10))

*Bloque de: [Teorema de Picard](<../Conceptos/Teorema de Picard.md#proof-end>)*

</details>

> [!IMPORTANT]
> **Demostración del lema 2.4.1**
>
> Para sistemas el lema se da sin demostración (para una ecuación escalar es el lema 1.4.1) ([L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5)).

> [!IMPORTANT]
> **El segmento $`[t_0-h,t_0]`$**
>
> «Más exactamente, trabajaremos con $`[t_0,t_0+h]`$»: la segunda mitad del intervalo no se trata ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema de Picard.
2. Lema 2.4.1: paso a la ecuación integral.
3. $`R`$, $`M`$, $`h`$, como en el teorema de Peano («el intervalo de Peano»).
4. La definición de las aproximaciones de Picard.
5. Plan: lemas 2.4.2–2.4.5.

## Qué más pueden preguntar

- Comparación con Peano: el mismo esquema con la ecuación integral, pero con aproximaciones de Picard en lugar de poligonales de Euler ([L5, diap. 5](../Fuentes/Texto/Lec05-es.md#s5), [L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7)).
- En la pizarra $`[t_0-h,t_0+h]`$ se llama «intervalo de Peano» ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)).

## Errores típicos

- La hipótesis del teorema de Picard no es solo la continuidad, sino también la lipschitzianidad local ([L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4)).
- $`R`$ es un rectángulo cerrado (desigualdades no estrictas); si no, no hay compacidad ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)).

## Preguntas relacionadas

- [Q27 Lema de las propiedades de las iteraciones de Picard](<Q27 Lema de las propiedades de las iteraciones de Picard.md>) — Lema sobre las propiedades de las aproximaciones de Picard.
- [Q28 Lema de la estimación de las iteraciones de Picard](<Q28 Lema de la estimación de las iteraciones de Picard.md>) — Lema de la estimación de las aproximaciones de Picard.
- [Q29 Lema de la convergencia uniforme de las iteraciones de Picard](<Q29 Lema de la convergencia uniforme de las iteraciones de Picard.md>) — Lema de la convergencia uniforme de las aproximaciones de Picard.
- [Q30 Conclusión de la demostración del teorema de Picard](<Q30 Conclusión de la demostración del teorema de Picard.md>) — Final de la demostración del teorema de Picard.
- [Q13 Teorema de Peano y lema de la ecuación integral equivalente](<Q13 Teorema de Peano y lema de la ecuación integral equivalente.md>) — Teorema de Peano. Lema de la ecuación integral equivalente.

## Tarjetas

#flashcards/ode

- **¿Teorema de Picard (2.4.1)?** — $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,loc}(G)`$ ⇒ $`\forall(t_0,x_0)\in G`$ el problema de Cauchy para $`x'=f(t,x)`$ tiene solución ([L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4))
- **¿Aproximaciones de Picard?** — $`\varphi_0\equiv x_0`$, $`\varphi_{m+1}(t)=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds`$ en $`[t_0,t_0+h]`$ ([L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7))

## Fuentes

- [L5, diap. 5](../Fuentes/Texto/Lec05-es.md#s5) · [transcripción Lec05, diapositiva 5](../Fuentes/Texto/Lec05-es.md#s5)
- [L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4) · [transcripción Lec08, diapositiva 4](../Fuentes/Texto/Lec08-es.md#s4)
- [L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5) · [transcripción Lec08, diapositiva 5](../Fuentes/Texto/Lec08-es.md#s5)
- [L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6) · [transcripción Lec08, diapositiva 6](../Fuentes/Texto/Lec08-es.md#s6)
- [L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7) · [transcripción Lec08, diapositiva 7](../Fuentes/Texto/Lec08-es.md#s7)
- [L8, diap. 8](../Fuentes/Texto/Lec08-es.md#s8) · [transcripción Lec08, diapositiva 8](../Fuentes/Texto/Lec08-es.md#s8)
- [L8, diap. 11](../Fuentes/Texto/Lec08-es.md#s11) · [transcripción Lec08, diapositiva 11](../Fuentes/Texto/Lec08-es.md#s11)
- [L9, diap. 4](../Fuentes/Texto/Lec09-es.md#s4) · [transcripción Lec09, diapositiva 4](../Fuentes/Texto/Lec09-es.md#s4)
- [L9, diap. 5](../Fuentes/Texto/Lec09-es.md#s5) · [transcripción Lec09, diapositiva 5](../Fuentes/Texto/Lec09-es.md#s5)
- [L9, diap. 8](../Fuentes/Texto/Lec09-es.md#s8) · [transcripción Lec09, diapositiva 8](../Fuentes/Texto/Lec09-es.md#s8)
- [L9, diap. 10](../Fuentes/Texto/Lec09-es.md#s10) · [transcripción Lec09, diapositiva 10](../Fuentes/Texto/Lec09-es.md#s10)

Notas: [Iteraciones de Picard](<../Conceptos/Iteraciones de Picard.md>), [Teorema de Picard](<../Conceptos/Teorema de Picard.md>), [Lema de las ecuaciones integrales equivalentes para sistemas](<../Conceptos/Lema de las ecuaciones integrales equivalentes para sistemas.md>)
