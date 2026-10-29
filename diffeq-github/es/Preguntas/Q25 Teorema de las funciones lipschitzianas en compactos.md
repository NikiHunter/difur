---
id: Q25
type: exam-question
number: 25
original: Теорема о липшицевых функциях на компактах.
status: draft
confidence: high
time_to_answer: 8 min
tags:
- exam
- ode/lipschitz
---
# Q25. Teorema de las funciones lipschitzianas en compactos.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q25 Teorema de las funciones lipschitzianas en compactos.md`](<../../../diffeq/es/Preguntas/Q25 Teorema de las funciones lipschitzianas en compactos.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 2.3.2: si $`f\in C(G)`$ y $`f\in\mathrm{Lip}_{x,loc}(G)`$, entonces $`f\in\mathrm{Lip}_x(K)`$ en todo compacto $`K\subset G`$ ([L7, diap. 11](../Fuentes/Texto/Lec07-es.md#s11)). Por reducción al absurdo: existen pares $`(t_m,\bar x_m)`$, $`(t_m,\bar{\bar x}_m)`$ con $`|f(t_m,\bar x_m)-f(t_m,\bar{\bar x}_m)|>L_m|\bar x_m-\bar{\bar x}_m|`$, $`L_m\to\infty`$; extraemos subsucesiones convergentes; para $`\bar x_0=\bar{\bar x}_0`$ se llega a una contradicción con la lipschitzianidad local, y para $`\bar x_0\neq\bar{\bar x}_0`$, con la acotación de la $`\mathcal F=\frac{|f(t,x)-f(t,y)|}{|x-y|}`$ continua ([L7, diap. 12](../Fuentes/Texto/Lec07-es.md#s12), [diap. 14](../Fuentes/Texto/Lec07-es.md#s14), [diap. 15](../Fuentes/Texto/Lec07-es.md#s15)).

## Respuesta detallada

### Definiciones

> **Definición 2.3.1**
>
> Diremos que una función $`f`$ satisface la **condición de Lipschitz respecto a la variable $`x`$ en $`H`$**
> ```math
> f\in\mathrm{Lip}_x(H),
> ```
> si $`\exists L>0`$ $`\forall(t,x^1),(t,x^2)\in H`$
> ```math
> |f(t,x^1)-f(t,x^2)|\leqslant L|x^1-x^2|.
> ```
> ([L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4))
>
> *Bloque de: [Condición de Lipschitz](<../Conceptos/Condición de Lipschitz.md#def>)*

> **Definición 2.3.2**
>
> Diremos que una función $`f`$ satisface **la condición de Lipschitz localmente en la variable $`x`$ en $`H`$**
> ```math
> f\in\mathrm{Lip}_{x,loc}(H),
> ```
> si $`\forall(t^0,x^0)\in H`$ existe un entorno $`U=U(t^0,x^0)`$ tal que $`f\in\mathrm{Lip}_x(U)`$. ([L7, diap. 5](../Fuentes/Texto/Lec07-es.md#s5))
>
> *Bloque de: [Condición de Lipschitz local](<../Conceptos/Condición de Lipschitz local.md#def>)*

### Teorema

> **Teorema 2.3.2 (pizarra «Funciones lipschitzianas en compactos»)**
>
> Sean $`G\subset\mathbb{R}^{m+1}_{t,x}`$, $`f:G\mapsto\mathbb{R}^m`$, $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,loc}(G)`$.
>
> Entonces en todo compacto $`K\subset G`$ la función $`f`$ satisface la condición de Lipschitz, es decir, $`f\in\mathrm{Lip}_x(K)`$. ([L7, diap. 11](../Fuentes/Texto/Lec07-es.md#s11))
>
> *Bloque de: [Teorema de las funciones lipschitzianas en compactos](<../Conceptos/Teorema de las funciones lipschitzianas en compactos.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

Razonamos por reducción al absurdo: $`A\Rightarrow B\iff\neg B\Rightarrow\neg A`$.

$`\exists K\subset G`$: $`\forall L>0`$ $`\exists(t,x_1)`$ y $`(t,x_2)\in K`$ tales que $`|f(t,x_1)-f(t,x_2)|>L|x_1-x_2|`$.

Consideremos $`\{L_m\}`$: $`L_m>0`$, $`L_m\to+\infty`$ para $`m\to+\infty`$ $`\Rightarrow`$ existen $`\{(t_m,\bar x_m)\}`$, $`\{(t_m,\bar{\bar x}_m)\}`$ tales que
```math
|f(t_m,\bar x_m)-f(t_m,\bar{\bar x}_m)|>L_m|\bar x_m-\bar{\bar x}_m|\qquad(*)
```
$`\{(t_{m_k},\bar x_{m_k})\}\subset K`$ $`\Rightarrow`$ $`(t_{m_k},\bar x_{m_k})\xrightarrow[k\to\infty]{}(t_0,\bar x_0)\in K`$. De $`\{(t_m,\bar{\bar x}_m)\}`$ extraemos la subsucesión con los mismos índices $`m_k`$ que tenía $`\{(t_{m_k},\bar x_{m_k})\}`$. ([L7, diap. 12](../Fuentes/Texto/Lec07-es.md#s12))

De los índices seleccionados extraemos una subsucesión convergente $`\{(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\}`$: $`(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\xrightarrow[\ell\to\infty]{}(t_0,\bar{\bar x}_0)\in K`$.

**1.** $`\bar x_0=\bar{\bar x}_0=x_0`$ $`\Rightarrow`$ $`(t_0,x_0)\in K`$; $`f\in\mathrm{Lip}_{x,loc}(G)`$ $`\Rightarrow`$ $`\exists U\ni(t_0,x_0)`$ y $`\exists L_0>0`$: $`\forall(t,x_1),(t,x_2)\in U`$
```math
|f(t,x_1)-f(t,x_2)|\le L_0|x_1-x_2|\qquad(**)\ \text{(aquí se cumple)}.
```
([L7, diap. 13](../Fuentes/Texto/Lec07-es.md#s13))

Por otro lado: $`(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})\to(t_0,x_0)`$, $`(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\to(t_0,x_0)`$, $`\ell\to+\infty`$, es decir, para $`m`$ suficientemente grande los puntos $`(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})`$ y $`(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})`$ caen en $`U`$. Pero entonces $`(*)`$ contradice $`(**)`$. ↯

**2.** $`\bar x_0\neq\bar{\bar x}_0`$. Consideremos $`\mathcal F(t,x,y)=\dfrac{|f(t,x)-f(t,y)|}{|x-y|}`$; $`\mathcal F`$ está definida para los puntos $`(t,x)\in G`$, $`(t,y)\in G`$, $`x\neq y`$; $`\mathcal F`$ es continua en algún entorno de $`V(t_0,\bar x_0,\bar{\bar x}_0)`$. ([L7, diap. 14](../Fuentes/Texto/Lec07-es.md#s14))

$`\Rightarrow`$ $`\exists\tilde L`$: $`\mathcal F\le\tilde L`$ en $`V`$ (en algún entorno). Pero para $`\ell`$ suficientemente grande $`(t_{m_{k_\ell}},\bar x_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\in V`$, y entonces
```math
\mathcal F(t_{m_{k_\ell}},\bar x_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})=\frac{|f(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})-f(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})|}{|\bar x_{m_{k_\ell}}-\bar{\bar x}_{m_{k_\ell}}|}\le\tilde L\qquad(***)
```
Y $`(***)`$ contradice $`(*)`$. ↯ ∎ ([L7, diap. 15](../Fuentes/Texto/Lec07-es.md#s15))

*Bloque de: [Teorema de las funciones lipschitzianas en compactos](<../Conceptos/Teorema de las funciones lipschitzianas en compactos.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 2.3.2.
2. La negación: sucesiones de pares y $`L_m\to\infty`$ $`(*)`$.
3. Elección de subsucesiones convergentes (índices comunes).
4. Caso 1: los límites coinciden: contradicción con $`(**)`$.
5. Caso 2: los límites son distintos: $`\mathcal F`$ está acotada en un entorno, contradicción con $`(*)`$.

## Qué más pueden preguntar

- Aplicación: estimaciones de las aproximaciones de Picard en el compacto $`R`$ ([L8, diap. 12](../Fuentes/Texto/Lec08-es.md#s12)).

## Errores típicos

- La continuidad de $`f`$ es necesaria: en ella se apoya la continuidad de $`\mathcal F`$ en el caso 2 ([L7, diap. 14](../Fuentes/Texto/Lec07-es.md#s14)).
- La subsucesión de la segunda sucesión se elige entre los índices $`m_k`$ ya seleccionados ([L7, diap. 13](../Fuentes/Texto/Lec07-es.md#s13)).

## Preguntas relacionadas

- [Q23 Condición de Lipschitz y condición de Lipschitz local](<Q23 Condición de Lipschitz y condición de Lipschitz local.md>) — La condición de Lipschitz. La condición de Lipschitz local.
- [Q24 Criterio de lipschitzianidad local](<Q24 Criterio de lipschitzianidad local.md>) — Criterio de lipschitzianidad local para funciones.
- [Q28 Lema de la estimación de las iteraciones de Picard](<Q28 Lema de la estimación de las iteraciones de Picard.md>) — Lema de la estimación de las aproximaciones de Picard.

## Tarjetas

#flashcards/ode

- **¿Teorema 2.3.2 de las funciones lipschitzianas en compactos?** — $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,loc}(G)`$ ⇒ $`f\in\mathrm{Lip}_x(K)`$ en todo compacto $`K\subset G`$ ([L7, diap. 11](../Fuentes/Texto/Lec07-es.md#s11))

## Fuentes

- [L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4) · [transcripción Lec07, diapositiva 4](../Fuentes/Texto/Lec07-es.md#s4)
- [L7, diap. 5](../Fuentes/Texto/Lec07-es.md#s5) · [transcripción Lec07, diapositiva 5](../Fuentes/Texto/Lec07-es.md#s5)
- [L7, diap. 11](../Fuentes/Texto/Lec07-es.md#s11) · [transcripción Lec07, diapositiva 11](../Fuentes/Texto/Lec07-es.md#s11)
- [L7, diap. 12](../Fuentes/Texto/Lec07-es.md#s12) · [transcripción Lec07, diapositiva 12](../Fuentes/Texto/Lec07-es.md#s12)
- [L7, diap. 13](../Fuentes/Texto/Lec07-es.md#s13) · [transcripción Lec07, diapositiva 13](../Fuentes/Texto/Lec07-es.md#s13)
- [L7, diap. 14](../Fuentes/Texto/Lec07-es.md#s14) · [transcripción Lec07, diapositiva 14](../Fuentes/Texto/Lec07-es.md#s14)
- [L7, diap. 15](../Fuentes/Texto/Lec07-es.md#s15) · [transcripción Lec07, diapositiva 15](../Fuentes/Texto/Lec07-es.md#s15)
- [L8, diap. 12](../Fuentes/Texto/Lec08-es.md#s12) · [transcripción Lec08, diapositiva 12](../Fuentes/Texto/Lec08-es.md#s12)

Notas: [Condición de Lipschitz](<../Conceptos/Condición de Lipschitz.md>), [Condición de Lipschitz local](<../Conceptos/Condición de Lipschitz local.md>), [Teorema de las funciones lipschitzianas en compactos](<../Conceptos/Teorema de las funciones lipschitzianas en compactos.md>)
