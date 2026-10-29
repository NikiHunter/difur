---
id: Q52
type: exam-question
number: 52
original: Существование и единственность решений линейной системы дифференциальных уравнений.
status: draft
confidence: low
time_to_answer: 3 min
tags:
- exam
- ode/linear-systems
---
# Q52. Existencia y unicidad de soluciones de un sistema lineal de ecuaciones diferenciales.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q52 Existencia y unicidad de soluciones de un sistema lineal.md`](<../../../diffeq/es/Preguntas/Q52 Existencia y unicidad de soluciones de un sistema lineal.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Un sistema lineal $`\frac{dx_i}{dt}=\sum_jp_{ij}(t)x_j+q_i(t)`$ con $`p_{ij},q_i\in C[a,b]`$ dadas ([L15, diap. 5](../Fuentes/Texto/Lec15-es.md#s5)), en forma vectorial $`\frac{dx}{dt}=\mathbb{P}(t)x+Q(t)`$ ([L15, diap. 6](../Fuentes/Texto/Lec15-es.md#s6)). Teorema 4.1.1: para $`\mathbb{P},Q\in C[a,b]`$ el problema de Cauchy tiene solución para cualquier $`(t_0,x_0)\in(a,b)\times\mathbb{R}^n`$, $`G=(a,b)\times\mathbb{R}^n`$ es un dominio de unicidad, y toda solución completa está definida en $`(a,b)`$; corolario: las soluciones que coinciden en un punto coinciden en $`(a,b)`$ ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7)).

## Respuesta detallada

### Definiciones

> **Sistema lineal (diapositiva «§1. Existencia y unicidad»)**
>
> ```math
> \begin{aligned}\frac{dx_1}{dt}&=p_{11}(t)x_1+p_{12}(t)x_2+\dots+p_{1n}(t)x_n+q_1(t)\\ \frac{dx_2}{dt}&=p_{21}(t)x_1+p_{22}(t)x_2+\dots+p_{2n}(t)x_n+q_2(t)\\ &\dots\dots\dots\\ \frac{dx_n}{dt}&=p_{n1}(t)x_1+p_{n2}(t)x_2+\dots+p_{nn}(t)x_n+q_n(t)\end{aligned}
> ```
> $`x_1,\dots,x_n`$ son funciones independientes ⟦A-L15P05⟧; $`p_{11},\dots,p_{nn},q_1,\dots,q_n\in C[a,b]`$ son funciones dadas. Esto es un **sistema lineal** de ecuaciones diferenciales. ([L15, diap. 5](../Fuentes/Texto/Lec15-es.md#s5))
>
> *Bloque de: [Sistema lineal de EDO](<../Conceptos/Sistema lineal de EDO.md#def>)*

> **Forma vectorial de un sistema lineal**
>
> ```math
> \mathbb{P}(t)=\begin{pmatrix}p_{11}(t)&\dots&p_{1n}(t)\\ \dots&\dots&\dots\\ p_{n1}(t)&\dots&p_{nn}(t)\end{pmatrix},\qquad Q(t)=\begin{pmatrix}q_1\\ \vdots\\ q_n\end{pmatrix},\qquad x(t)=\begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix};
> ```
> ```math
> \frac{dx}{dt}=\mathbb{P}(t)x+Q(t)=:f(t,x).
> ```
> ([L15, diap. 6](../Fuentes/Texto/Lec15-es.md#s6))
>
> *Bloque de: [Sistema lineal de EDO](<../Conceptos/Sistema lineal de EDO.md#def2>)*

### Teorema

> **Teorema 4.1.1**
>
> Sea $`\mathbb{P}(t),Q(t)\in C[a,b]`$. Entonces
> 1. $`\forall(t_0,x_0)\in(a,b)\times\mathbb{R}^n`$ existe una solución del problema de Cauchy.
> 2. $`G=(a,b)\times\mathbb{R}^n`$ es un dominio de unicidad.
> 3. Toda solución completa está definida en $`(a,b)`$.
>
> ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7))
>
> *Bloque de: [Teorema de existencia y unicidad para sistemas lineales](<../Conceptos/Teorema de existencia y unicidad para sistemas lineales.md#thm>)*

> **Corolario**
>
> Sean $`\varphi_1`$, $`\varphi_2`$ soluciones de un sistema lineal en $`(a,b)`$ y supongamos que existe $`t_0\in(a,b)`$ tal que $`\varphi_1(t_0)=\varphi_2(t_0)`$. Entonces $`\varphi_1\equiv\varphi_2`$ en $`(a,b)`$. ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7))
>
> *Bloque de: [Teorema de existencia y unicidad para sistemas lineales](<../Conceptos/Teorema de existencia y unicidad para sistemas lineales.md#cor>)*

Una posible deducción a partir de los teoremas del capítulo 2: en el bloque «Complemento fuera del material de las clases» de la nota [Teorema de existencia y unicidad para sistemas lineales](<../Conceptos/Teorema de existencia y unicidad para sistemas lineales.md>) ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7)).

> [!IMPORTANT]
> **Demostración del teorema 4.1.1**
>
> La diapositiva solo da los enunciados del teorema y del corolario ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7)).

## Esquema de la respuesta (qué decir, por orden)

1. Un sistema lineal y su forma vectorial.
2. Teorema 4.1.1: tres puntos.
3. El corolario de la coincidencia de soluciones.
4. Dónde se usa: teoremas 4.2.2, 4.2.4.

## Qué más pueden preguntar

- La misma reducción para una EDL-$`n`$: teorema 3.1.1 ([L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11)).
- El corolario se usa en los teoremas 4.2.2 y 4.2.4 ([L15, diap. 14](../Fuentes/Texto/Lec15-es.md#s14), [diap. 19](../Fuentes/Texto/Lec15-es.md#s19)).

## Errores típicos

- «$`x_1,\dots,x_n`$ son funciones independientes» en la diapositiva: por el sentido, funciones incógnitas ⟦A-L15P05⟧ ([L15, diap. 5](../Fuentes/Texto/Lec15-es.md#s5)).
- El punto 3 es una particularidad de los sistemas lineales: la solución completa está definida en todo $`(a,b)`$ ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7)).

## Preguntas relacionadas

- [Q40 Teorema de existencia y unicidad para EDL-n](<Q40 Teorema de existencia y unicidad para EDL-n.md>) — Teorema de existencia y unicidad para una EDL-n.
- [Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo](<Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo.md>) — Teorema del conjunto de soluciones de un sistema lineal homogéneo.
- [Q34 Teorema de existencia y unicidad](<Q34 Teorema de existencia y unicidad.md>) — Teorema de existencia y unicidad.

## Tarjetas

#flashcards/ode

- **¿Teorema 4.1.1 sobre un sistema lineal?** — $`\mathbb{P},Q\in C[a,b]`$ ⇒ el problema de Cauchy tiene solución, $`G=(a,b)\times\mathbb{R}^n`$ es un dominio de unicidad y las soluciones completas están definidas en $`(a,b)`$ ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7))

## Fuentes

- [L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11) · [transcripción Lec11b, diapositiva 11](../Fuentes/Texto/Lec11b-es.md#s11)
- [L15, diap. 5](../Fuentes/Texto/Lec15-es.md#s5) · [transcripción Lec15, diapositiva 5](../Fuentes/Texto/Lec15-es.md#s5)
- [L15, diap. 6](../Fuentes/Texto/Lec15-es.md#s6) · [transcripción Lec15, diapositiva 6](../Fuentes/Texto/Lec15-es.md#s6)
- [L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7) · [transcripción Lec15, diapositiva 7](../Fuentes/Texto/Lec15-es.md#s7)
- [L15, diap. 14](../Fuentes/Texto/Lec15-es.md#s14) · [transcripción Lec15, diapositiva 14](../Fuentes/Texto/Lec15-es.md#s14)
- [L15, diap. 19](../Fuentes/Texto/Lec15-es.md#s19) · [transcripción Lec15, diapositiva 19](../Fuentes/Texto/Lec15-es.md#s19)

Notas: [Sistema lineal de EDO](<../Conceptos/Sistema lineal de EDO.md>), [Teorema de existencia y unicidad para sistemas lineales](<../Conceptos/Teorema de existencia y unicidad para sistemas lineales.md>)
