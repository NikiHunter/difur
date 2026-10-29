---
id: Q10
type: exam-question
number: 10
original: Уравнения в полных дифференциалах.
status: draft
confidence: high
time_to_answer: 10 min
tags:
- exam
- ode/first-order-methods
---
# Q10. Ecuaciones exactas.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q10 Ecuaciones exactas.md`](<../../../diffeq/es/Preguntas/Q10 Ecuaciones exactas.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> La ecuación $`m\,dx+n\,dy=0`$ ($`m,n\in C(G)`$) es exacta si $`\exists u\in C^1(G)`$: $`u_x=m`$, $`u_y=n`$; tal $`u`$ es una integral (teorema 1.3.2) ([L3, diap. 8](../Fuentes/Texto/Lec03-es.md#s8)). En un rectángulo $`G`$ con $`m,n\in C^1(G)`$ el criterio es $`\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}`$ (teorema 1.3.3) ([L3, diap. 10](../Fuentes/Texto/Lec03-es.md#s10)); $`u`$ se halla con la fórmula $`u=\int_{x_0}^xm(s,y)ds+\int_{y_0}^yn(x_0,t)dt`$ ([L3, diap. 14](../Fuentes/Texto/Lec03-es.md#s14)).

## Respuesta detallada

### Definiciones

> **Definición 1.3.1**
>
> La ecuación (1.3.1) se llama **ecuación exacta** (ecuación en diferenciales totales) si $`\exists`$ una función $`u(x,y)\in C^1(G)`$ tal que
> ```math
> \frac{\partial u}{\partial x}=m,\qquad\frac{\partial u}{\partial y}=n.
> ```
> ([L3, diap. 8](../Fuentes/Texto/Lec03-es.md#s8))
>
> *Bloque de: [Ecuación exacta](<../Conceptos/Ecuación exacta.md#def>)*

### Teorema

> **Teorema 1.3.2**
>
> Una función $`u(x,y)\in C^1(G)`$ tal que $`\dfrac{\partial u}{\partial x}=m`$ y $`\dfrac{\partial u}{\partial y}=n`$ es una integral de la ecuación exacta (1.3.1). ([L3, diap. 8](../Fuentes/Texto/Lec03-es.md#s8))
>
> *Bloque de: [Teorema de la integral de una ecuación exacta](<../Conceptos/Teorema de la integral de una ecuación exacta.md#thm>)*

> **Teorema 1.3.3**
>
> Sea $`G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2`$ y sea $`m,n\in C^1(G)`$. Entonces
> ```math
> m(x,y)dx+n(x,y)dy=0\ \text{es una ecuación exacta}
> \quad\Updownarrow\quad
> \frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}\ \ \text{en}\ G.
> ```
> ([L3, diap. 10](../Fuentes/Texto/Lec03-es.md#s10))
>
> *Bloque de: [Criterio de ecuación exacta](<../Conceptos/Criterio de ecuación exacta.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

```math
\begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}=\begin{vmatrix}m&n\\ m&n\end{vmatrix}\equiv0\quad\text{en}\ G. \ ∎
```
([L3, diap. 9](../Fuentes/Texto/Lec03-es.md#s9))

*Bloque de: [Teorema de la integral de una ecuación exacta](<../Conceptos/Teorema de la integral de una ecuación exacta.md#proof>)*

</details>

<details>
<summary><b>Demostración (pizarras)</b></summary>

**(N)** Nuestra ecuación es una ecuación exacta $`\Rightarrow`$ $`\exists\,u\in C^1(G)`$: $`\dfrac{\partial u}{\partial x}=m`$ y $`\dfrac{\partial u}{\partial y}=n`$;
```math
\frac{\partial m}{\partial y}=\frac{\partial}{\partial y}\Bigl(\frac{\partial u}{\partial x}\Bigr)=\frac{\partial^2u}{\partial x\partial y}\in C(G),\ \text{pues}\ m\in C^1;\qquad
\frac{\partial n}{\partial x}=\frac{\partial}{\partial x}\Bigl(\frac{\partial u}{\partial y}\Bigr)=\frac{\partial^2u}{\partial y\partial x}\in C(G),\ \text{pues}\ n\in C^1
```
$`\Rightarrow`$ $`\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}`$ ✓.

**(S)** $`\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}`$ $`\Rightarrow`$ hay que construir $`u`$. Supongamos primero que se cumple $`\dfrac{\partial u}{\partial x}=m`$:
```math
u(x,y)=\int_{x_0}^{x}m(s,y)ds+\varphi(y)\ \Rightarrow\ \frac{\partial u}{\partial y}(x,y)=\frac{\partial}{\partial y}\Bigl(\int_{x_0}^{x}m(s,y)ds\Bigr)+\varphi'(y)
```
(figura: el rectángulo $`(a,b)\times(\alpha,\beta)`$, el punto $`x_0`$ y un segmento horizontal a la altura $`y`$). ([L3, diap. 11](../Fuentes/Texto/Lec03-es.md#s11))

Recordatorio: $`\displaystyle\int_c^d f(x,\gamma)dx`$, $`f\in C`$, $`\dfrac{\partial f}{\partial\gamma}\in C`$ $`\Rightarrow`$ $`\dfrac{\partial}{\partial\gamma}\Bigl(\int_c^d f(x,\gamma)dx\Bigr)=\int_c^d\dfrac{\partial f}{\partial\gamma}(x,\gamma)dx`$.
```math
\frac{\partial u}{\partial y}=\int_{x_0}^{x}\frac{\partial}{\partial y}m(s,y)ds+\varphi'(y)\overset{\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}}{=}\int_{x_0}^{x}\frac{\partial n}{\partial x}(s,y)ds+\varphi'(y)=n(x,y)-n(x_0,y)+\varphi'(y).
```
Así hemos obtenido que $`\dfrac{\partial u}{\partial y}=n(x,y)-n(x_0,y)+\varphi'(y)`$. Necesitamos que $`\dfrac{\partial u}{\partial y}=n(x,y)`$
```math
\Rightarrow\ \varphi'(y)=n(x_0,y),\ y_0\in(\alpha,\beta)\ \Rightarrow\ \varphi(y)=\int_{y_0}^{y}n(x_0,t)dt
```
```math
\Rightarrow\ U(x,y)\equiv\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt,\qquad x_0\in(a,b),\ y_0\in(\alpha,\beta). \ ∎
```
([L3, diap. 12](../Fuentes/Texto/Lec03-es.md#s12))

Si hubiéramos empezado por una recta vertical, obtendríamos $`U(x,y)=\displaystyle\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt`$. ([L3, diap. 13](../Fuentes/Texto/Lec03-es.md#s13))

*Bloque de: [Criterio de ecuación exacta](<../Conceptos/Criterio de ecuación exacta.md#proof>)*

</details>

### Método

> [!TIP]
> **Algoritmo**
>
> 1. Comprobar el criterio $`\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}`$ en $`G`$ ([teorema 1.3.3](<../Conceptos/Criterio de ecuación exacta.md>), $`m,n\in C^1(G)`$). ([L3, diap. 10](../Fuentes/Texto/Lec03-es.md#s10))
> 2. La solución del problema de Cauchy con datos iniciales $`(x_0,y_0)\in G`$ para la ecuación (1.3.1) se halla con las fórmulas
> ```math
> u(x,y)=\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt
> ```
> o
> ```math
> u(x,y)=\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt,
> ```
> donde $`x_0\in(a,b)`$, $`y_0\in(\alpha,\beta)`$. ([L3, diap. 14](../Fuentes/Texto/Lec03-es.md#s14))
>
> *Bloque de: [Resolución de la ecuación exacta](<../Conceptos/Resolución de la ecuación exacta.md#algo>)*

## Esquema de la respuesta (qué decir, por orden)

1. La definición 1.3.1 y la diferencial total $`du`$.
2. Teorema 1.3.2: $`u`$ es una integral.
3. Teorema 1.3.3: la necesidad mediante la igualdad de las derivadas cruzadas.
4. Suficiencia: construimos $`u`$ integrando respecto a $`x`$ y elegimos $`\varphi(y)`$.
5. Las fórmulas finales para $`u`$ (dos).

## Qué más pueden preguntar

- La segunda fórmula: «si hubiéramos empezado por la recta vertical» ([L3, diap. 13](../Fuentes/Texto/Lec03-es.md#s13)).
- Derivación de una integral respecto a un parámetro: un recordatorio en la pizarra ([L3, diap. 12](../Fuentes/Texto/Lec03-es.md#s12)).
- Si el criterio no se cumple: el factor integrante, Q11 ([L3, diap. 15](../Fuentes/Texto/Lec03-es.md#s15)).

## Errores típicos

- El teorema 1.3.3 se demuestra para un rectángulo $`G=(a,b)\times(\alpha,\beta)`$ y $`m,n\in C^1(G)`$ ([L3, diap. 10](../Fuentes/Texto/Lec03-es.md#s10)).
- En el segundo término de la fórmula $`x`$ está fijo: $`n(x_0,t)`$ ([L3, diap. 14](../Fuentes/Texto/Lec03-es.md#s14)).

## Preguntas relacionadas

- [Q07 Integral e integral suave](<Q07 Integral e integral suave.md>) — Los conceptos de integral e integral suave para una ecuación en forma simétrica.
- [Q11 Factor integrante](<Q11 Factor integrante.md>) — Factor integrante. Teorema de existencia de un factor integrante.
- [Q08 Ecuaciones con variables separadas](<Q08 Ecuaciones con variables separadas.md>) — Ecuaciones con variables separadas.

## Tarjetas

#flashcards/ode

- **¿Criterio de ecuación exacta (teorema 1.3.3)?** — En $`G=(a,b)\times(\alpha,\beta)`$, $`m,n\in C^1(G)`$: la ecuación es exacta ⇔ $`\partial m/\partial y=\partial n/\partial x`$ ([L3, diap. 10](../Fuentes/Texto/Lec03-es.md#s10))
- **¿Fórmula de $`u`$ en una ecuación exacta?** — $`u=\int_{x_0}^xm(s,y)ds+\int_{y_0}^yn(x_0,t)dt`$ o $`\int_{x_0}^xm(s,y_0)ds+\int_{y_0}^yn(x,t)dt`$ ([L3, diap. 14](../Fuentes/Texto/Lec03-es.md#s14))

## Fuentes

- [L3, diap. 8](../Fuentes/Texto/Lec03-es.md#s8) · [transcripción Lec03, diapositiva 8](../Fuentes/Texto/Lec03-es.md#s8)
- [L3, diap. 9](../Fuentes/Texto/Lec03-es.md#s9) · [transcripción Lec03, diapositiva 9](../Fuentes/Texto/Lec03-es.md#s9)
- [L3, diap. 10](../Fuentes/Texto/Lec03-es.md#s10) · [transcripción Lec03, diapositiva 10](../Fuentes/Texto/Lec03-es.md#s10)
- [L3, diap. 11](../Fuentes/Texto/Lec03-es.md#s11) · [transcripción Lec03, diapositiva 11](../Fuentes/Texto/Lec03-es.md#s11)
- [L3, diap. 12](../Fuentes/Texto/Lec03-es.md#s12) · [transcripción Lec03, diapositiva 12](../Fuentes/Texto/Lec03-es.md#s12)
- [L3, diap. 13](../Fuentes/Texto/Lec03-es.md#s13) · [transcripción Lec03, diapositiva 13](../Fuentes/Texto/Lec03-es.md#s13)
- [L3, diap. 14](../Fuentes/Texto/Lec03-es.md#s14) · [transcripción Lec03, diapositiva 14](../Fuentes/Texto/Lec03-es.md#s14)
- [L3, diap. 15](../Fuentes/Texto/Lec03-es.md#s15) · [transcripción Lec03, diapositiva 15](../Fuentes/Texto/Lec03-es.md#s15)

Notas: [Ecuación exacta](<../Conceptos/Ecuación exacta.md>), [Teorema de la integral de una ecuación exacta](<../Conceptos/Teorema de la integral de una ecuación exacta.md>), [Criterio de ecuación exacta](<../Conceptos/Criterio de ecuación exacta.md>), [Resolución de la ecuación exacta](<../Conceptos/Resolución de la ecuación exacta.md>)
