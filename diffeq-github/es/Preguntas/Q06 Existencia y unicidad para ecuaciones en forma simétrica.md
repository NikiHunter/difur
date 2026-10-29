---
id: Q06
type: exam-question
number: 6
original: Теоремы существования и единственности решения задачи Коши для ДУ 1-го порядка в симметричной форме.
status: draft
confidence: high
time_to_answer: 12 min
tags:
- exam
- ode/symmetric-form
---
# Q06. Teoremas de existencia y unicidad de la solución del problema de Cauchy para una ED de primer orden en forma simétrica.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q06 Existencia y unicidad para ecuaciones en forma simétrica.md`](<../../../diffeq/es/Preguntas/Q06 Existencia y unicidad para ecuaciones en forma simétrica.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 1.2.1: si $`(x_0,y_0)`$ es un punto no singular y $`m,n\in C(G)`$, el problema de Cauchy tiene solución; demostración: en un entorno donde $`n\neq0`$, se aplica el teorema de Peano a $`y'=-\frac mn`$ ([L2, diap. 10](../Fuentes/Texto/Lec02-es.md#s10), [diap. 11](../Fuentes/Texto/Lec02-es.md#s11)). Teorema 1.2.2: para $`m\cdot n\neq0`$ en $`(x_0,y_0)`$ la función inversa $`x=\varphi^{-1}(y)`$ de una solución de (1.2.2) resuelve (1.2.3) ([L2, diap. 12](../Fuentes/Texto/Lec02-es.md#s12)). Teorema 1.2.3: para $`m,n\in C^1(G)`$ y $`m\cdot n\neq0`$ el punto $`(x_0,y_0)`$ es un punto de unicidad; corolario: por él pasa una única curva integral ([L2, diap. 16](../Fuentes/Texto/Lec02-es.md#s16), [diap. 18](../Fuentes/Texto/Lec02-es.md#s18)).

## Respuesta detallada

### Definiciones

> **Definición 1.2.4**
>
> Un punto $`(x_0,y_0)`$ se llama **punto de unicidad de la ecuación (1.2.1)** si es *a la vez* punto de unicidad de las ecuaciones (1.2.2) y (1.2.3). ([L2, diap. 15](../Fuentes/Texto/Lec02-es.md#s15))
>
> *Bloque de: [Punto de unicidad de una ecuación en forma simétrica](<../Conceptos/Punto de unicidad de una ecuación en forma simétrica.md#def>)*

### Teorema

> **Teorema 1.2.1**
>
> Sea el punto $`(x_0,y_0)\in G`$ un punto no singular de la ecuación (1.2.1) y sea $`m,n\in C(G)`$.
> ```math
> \Downarrow
> ```
> Existe una solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$. ([L2, diap. 10](../Fuentes/Texto/Lec02-es.md#s10))
>
> *Bloque de: [Teorema de existencia para ecuaciones en forma simétrica](<../Conceptos/Teorema de existencia para ecuaciones en forma simétrica.md#thm>)*

> **Teorema 1.2.2**
>
> Sea $`m,n\in C(G)`$, sea $`(x_0,y_0)\in G`$ y sea
> ```math
> m(x_0,y_0)\cdot n(x_0,y_0)\neq0.
> ```
> Supongamos además que $`y=\varphi(x)`$ es solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ para la ecuación (1.2.2).
>
> Entonces $`x=\varphi^{-1}(y)`$ es solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ para la ecuación (1.2.3) en algún intervalo que contiene $`y_0`$. ([L2, diap. 12](../Fuentes/Texto/Lec02-es.md#s12))
>
> *Bloque de: [Teorema de la función inversa para ecuaciones en forma simétrica](<../Conceptos/Teorema de la función inversa para ecuaciones en forma simétrica.md#thm>)*

> **Teorema 1.2.3**
>
> Sea $`m,n\in C^1(G)`$, sea $`(x_0,y_0)\in G`$ y sea
> ```math
> m(x_0,y_0)\cdot n(x_0,y_0)\neq0.
> ```
> Entonces $`(x_0,y_0)`$ es un punto de unicidad de la ecuación (1.2.1). ([L2, diap. 16](../Fuentes/Texto/Lec02-es.md#s16))
>
> *Bloque de: [Teorema de unicidad para ecuaciones en forma simétrica](<../Conceptos/Teorema de unicidad para ecuaciones en forma simétrica.md#thm>)*

> **Corolario**
>
> Sea $`m,n\in C^1(G)`$, sea $`(x_0,y_0)\in G`$ y sea $`m(x_0,y_0)\cdot n(x_0,y_0)\neq0`$.
>
> Entonces por el punto $`(x_0,y_0)`$ pasa una única curva integral. ([L2, diap. 18](../Fuentes/Texto/Lec02-es.md#s18))
>
> *Bloque de: [Teorema de unicidad para ecuaciones en forma simétrica](<../Conceptos/Teorema de unicidad para ecuaciones en forma simétrica.md#cor>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

Supongamos (para fijar ideas) que $`n(x_0,y_0)\neq0`$.

$`n\in C(G)`$, $`n(x_0,y_0)\neq0`$ $`\Rightarrow`$ por el teorema de conservación del signo de una función continua podemos afirmar que $`\exists\,U(x_0,y_0)\subset G`$: $`n(x,y)\neq0`$ $`\forall(x,y)\in U(x_0,y_0)`$.

Además, $`y'=\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)}=:f(x,y)`$; $`f(x,y)`$ está definida en $`U(x_0,y_0)`$ y es continua en $`U(x_0,y_0)`$, pues $`m,n\in C(G)`$ y $`n\neq0`$.

$`\Rightarrow`$ por el [teorema de Peano](<../Conceptos/Teorema de Peano.md>) $`\Rightarrow`$ $`\exists`$ una solución $`y=y(x)`$ en algún intervalo $`(a,b)\ni x_0`$: $`y(x_0)=y_0`$. ∎ ([L2, diap. 11](../Fuentes/Texto/Lec02-es.md#s11))

*Bloque de: [Teorema de existencia para ecuaciones en forma simétrica](<../Conceptos/Teorema de existencia para ecuaciones en forma simétrica.md#proof>)*

</details>

<details>
<summary><b>Demostración (pizarras)</b></summary>

$`m,n\in C(G)`$, $`m(x_0,y_0)\cdot n(x_0,y_0)\neq0`$ $`\Rightarrow`$ (teorema de conservación del signo de una función continua) $`\exists\,U(x_0,y_0)\subset G`$: $`m(x,y)\cdot n(x,y)\neq0`$ $`\forall(x,y)\in U(x_0,y_0)`$.

Por hipótesis $`\varphi`$ es solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ para (1.2.2) $`\Rightarrow`$
```math
\begin{cases}\varphi\ \text{está definida en}\ (a,b)\ni x_0,\\ \exists\,\varphi'\ \text{en}\ (a,b),\\ \dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))},\\ \varphi(x_0)=y_0.\end{cases}
```
([L2, diap. 13](../Fuentes/Texto/Lec02-es.md#s13))

$`m(x,y)\cdot n(x,y)\neq0`$ $`\forall(x,y)\in U(x_0,y_0)`$ $`\Rightarrow`$ $`-\dfrac{m(x,y)}{n(x,y)}\neq0`$ $`\forall(x,y)\in U(x_0,y_0)`$
$`\Rightarrow`$ $`\varphi'=\dfrac{d\varphi}{dx}=-\dfrac{m(x,y)}{n(x,y)}\neq0`$ en algún intervalo $`(a,b)\ni x_0`$; $`\varphi'\in C([a,b])`$
$`\Rightarrow`$ $`\varphi`$ es estrictamente monótona en $`(a,b)\ni x_0`$
$`\Rightarrow`$ $`\exists\,\varphi^{-1}=\varphi^{-1}(y)`$ en $`(\alpha,\beta)\ni y_0`$ $`\Rightarrow`$ $`\varphi^{-1}\in C([\alpha,\beta])`$;
```math
\frac{d}{dy}\varphi^{-1}(y)=\frac{1}{\varphi'(x)}=\frac{1}{\varphi'(\varphi^{-1}(y))}=-\frac{n(\varphi^{-1}(y),y)}{m(\varphi^{-1}(y),y)};
```
$`\varphi(x_0)=\varphi(\varphi^{-1}(y_0))=y_0`$ $`\Rightarrow`$ $`x_0=\varphi^{-1}(y_0)`$ ⟦T-L02P14⟧. ∎ ([L2, diap. 14](../Fuentes/Texto/Lec02-es.md#s14))

*Bloque de: [Teorema de la función inversa para ecuaciones en forma simétrica](<../Conceptos/Teorema de la función inversa para ecuaciones en forma simétrica.md#proof>)*

</details>

<details>
<summary><b>Demostración (pizarra)</b></summary>

Primero nos ocupamos de la ecuación (1.2.2): $`y'=-\dfrac{m(x,y)}{n(x,y)}`$ $`\Rightarrow`$ $`-\dfrac{m(x,y)}{n(x,y)}\in C^1(G)`$ $`=:f(x,y)`$;
```math
\frac{\partial f}{\partial y}=-\frac{\partial}{\partial y}\left(\frac{m(x,y)}{n(x,y)}\right)=-\frac{m_y\cdot n-m\cdot n_y}{n^2}\in C(U(x_0,y_0)),
```
en la que $`m(x,y)\cdot n(x,y)\neq0`$.

$`\Rightarrow`$ por el teorema de unicidad para una ED de primer orden resuelta respecto a la derivada, $`\Rightarrow`$ $`(x^0,y^0)`$ es un punto de unicidad de (1.2.2).

El caso (1.2.3) se trata de manera análoga. ∎ ([L2, diap. 17](../Fuentes/Texto/Lec02-es.md#s17))

*Bloque de: [Teorema de unicidad para ecuaciones en forma simétrica](<../Conceptos/Teorema de unicidad para ecuaciones en forma simétrica.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. Punto no singular; el teorema 1.2.1 y su demostración mediante la conservación del signo y el teorema de Peano.
2. Teorema 1.2.2: monotonía de $`\varphi`$ y derivada de la función inversa.
3. La definición 1.2.4 de punto de unicidad de (1.2.1).
4. Teorema 1.2.3: $`\partial f/\partial y`$ es continua donde $`m\cdot n\neq0`$; remisión al teorema 1.1.2.
5. El corolario de la curva integral única.

## Qué más pueden preguntar

- Los enunciados del teorema de Peano ([L1, diap. 11](../Fuentes/Texto/Lec01-es.md#s11)) y del teorema de unicidad 1.1.2 ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12)).
- Puntos singulares y no singulares — Q5 ([L2, diap. 9](../Fuentes/Texto/Lec02-es.md#s9)).

## Errores típicos

- Lapsus en la pizarra del teorema 1.2.2: $`x_0=\varphi^{-1}(x_0)`$; lo correcto es $`\varphi^{-1}(y_0)`$ ⟦T-L02P14⟧ ([L2, diap. 14](../Fuentes/Texto/Lec02-es.md#s14)).
- El teorema 1.2.1 solo requiere $`m,n\in C(G)`$ y que el punto sea no singular, mientras que el 1.2.3 requiere $`m,n\in C^1(G)`$ y $`m\cdot n\neq0`$ ([L2, diap. 10](../Fuentes/Texto/Lec02-es.md#s10), [diap. 16](../Fuentes/Texto/Lec02-es.md#s16)).

## Preguntas relacionadas

- [Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular](<Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular.md>) — ED de primer orden en forma simétrica. Solución del problema de Cauchy. Punto singular.
- [Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares](<Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares.md>) — Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.
- [Q07 Integral e integral suave](<Q07 Integral e integral suave.md>) — Los conceptos de integral e integral suave para una ecuación en forma simétrica.

## Tarjetas

#flashcards/ode

- **¿Condiciones del teorema de existencia 1.2.1?** — $`(x_0,y_0)`$ es un punto no singular de (1.2.1), $`m,n\in C(G)`$ ([L2, diap. 10](../Fuentes/Texto/Lec02-es.md#s10))
- **¿Condiciones del teorema de unicidad 1.2.3?** — $`m,n\in C^1(G)`$ y $`m(x_0,y_0)\cdot n(x_0,y_0)\neq0`$ ([L2, diap. 16](../Fuentes/Texto/Lec02-es.md#s16))

## Fuentes

- [L1, diap. 11](../Fuentes/Texto/Lec01-es.md#s11) · [transcripción Lec01, diapositiva 11](../Fuentes/Texto/Lec01-es.md#s11)
- [L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12) · [transcripción Lec01, diapositiva 12](../Fuentes/Texto/Lec01-es.md#s12)
- [L2, diap. 9](../Fuentes/Texto/Lec02-es.md#s9) · [transcripción Lec02, diapositiva 9](../Fuentes/Texto/Lec02-es.md#s9)
- [L2, diap. 10](../Fuentes/Texto/Lec02-es.md#s10) · [transcripción Lec02, diapositiva 10](../Fuentes/Texto/Lec02-es.md#s10)
- [L2, diap. 11](../Fuentes/Texto/Lec02-es.md#s11) · [transcripción Lec02, diapositiva 11](../Fuentes/Texto/Lec02-es.md#s11)
- [L2, diap. 12](../Fuentes/Texto/Lec02-es.md#s12) · [transcripción Lec02, diapositiva 12](../Fuentes/Texto/Lec02-es.md#s12)
- [L2, diap. 13](../Fuentes/Texto/Lec02-es.md#s13) · [transcripción Lec02, diapositiva 13](../Fuentes/Texto/Lec02-es.md#s13)
- [L2, diap. 14](../Fuentes/Texto/Lec02-es.md#s14) · [transcripción Lec02, diapositiva 14](../Fuentes/Texto/Lec02-es.md#s14)
- [L2, diap. 15](../Fuentes/Texto/Lec02-es.md#s15) · [transcripción Lec02, diapositiva 15](../Fuentes/Texto/Lec02-es.md#s15)
- [L2, diap. 16](../Fuentes/Texto/Lec02-es.md#s16) · [transcripción Lec02, diapositiva 16](../Fuentes/Texto/Lec02-es.md#s16)
- [L2, diap. 17](../Fuentes/Texto/Lec02-es.md#s17) · [transcripción Lec02, diapositiva 17](../Fuentes/Texto/Lec02-es.md#s17)
- [L2, diap. 18](../Fuentes/Texto/Lec02-es.md#s18) · [transcripción Lec02, diapositiva 18](../Fuentes/Texto/Lec02-es.md#s18)

Notas: [Punto de unicidad de una ecuación en forma simétrica](<../Conceptos/Punto de unicidad de una ecuación en forma simétrica.md>), [Teorema de existencia para ecuaciones en forma simétrica](<../Conceptos/Teorema de existencia para ecuaciones en forma simétrica.md>), [Teorema de la función inversa para ecuaciones en forma simétrica](<../Conceptos/Teorema de la función inversa para ecuaciones en forma simétrica.md>), [Teorema de unicidad para ecuaciones en forma simétrica](<../Conceptos/Teorema de unicidad para ecuaciones en forma simétrica.md>)
