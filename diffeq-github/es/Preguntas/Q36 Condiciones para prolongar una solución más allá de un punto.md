---
id: Q36
type: exam-question
number: 36
original: Необходимые и достаточные условия продолжимости решения за точку.
status: draft
confidence: medium
time_to_answer: 8 min
tags:
- exam
- ode/extension
---
# Q36. Condiciones necesarias y suficientes para prolongar una solución más allá de un punto.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q36 Condiciones para prolongar una solución más allá de un punto.md`](<../../../diffeq/es/Preguntas/Q36 Condiciones para prolongar una solución más allá de un punto.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 2.6.1: una solución $`\varphi`$ en $`(a,b)`$ es prolongable a la derecha más allá de $`b`$ $`\Leftrightarrow`$ existe $`\lim_{t\to b-0}\varphi(t)=\beta`$ y $`(b,\beta)\in G`$ ([L10, diap. 10](../Fuentes/Texto/Lec10-es.md#s10)). (N): la prolongación $`\psi`$ es continua en el punto interior $`b`$, $`\beta=\psi(b)`$ ([L10, diap. 11](../Fuentes/Texto/Lec10-es.md#s11)). (S): por el teorema de Picard resolvemos el problema de Cauchy con datos iniciales $`(b,\beta)`$, pegamos $`\psi=\varphi`$ en $`(a,b)`$ y $`\psi=\varphi_1`$ en $`[b,b_2)`$, y comprobamos la ecuación integral ([L10, diap. 12](../Fuentes/Texto/Lec10-es.md#s12), [diap. 13](../Fuentes/Texto/Lec10-es.md#s13)).

## Respuesta detallada

### Definiciones

> **Definición 2.6.1**
>
> Diremos que una solución $`\varphi(t)`$ es **prolongable a la derecha más allá del punto $`b`$** si $`\exists\,\psi(t)`$ es una solución en un intervalo $`(a,b_1)`$, $`b_1>b`$, tal que
> ```math
> \varphi(t)=\psi(t)\qquad\forall t\in(a,b).
> ```
> La función $`\psi(t)`$ se llama **prolongación** de $`\varphi(t)`$ más allá del punto $`b`$. ([L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9))
>
> *Bloque de: [Prolongación de una solución](<../Conceptos/Prolongación de una solución.md#def>)*

### Teorema

> **Teorema 2.6.1**
>
> Una solución $`\varphi(t)`$ en $`(a,b)`$ es prolongable a la derecha más allá del punto $`b`$ si y solo si
> 1. $`\exists\lim\limits_{t\to b-0}\varphi(t)=\beta`$,
> 2. $`(b,\beta)\in G`$.
>
> ([L10, diap. 10](../Fuentes/Texto/Lec10-es.md#s10))
>
> *Bloque de: [Condiciones necesarias y suficientes para prolongar una solución](<../Conceptos/Condiciones necesarias y suficientes para prolongar una solución.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

**(N) ($`\Rightarrow`$)** Sea $`\varphi`$ prolongable a la derecha $`\Rightarrow`$ $`\exists\,\psi`$ una solución en $`(a,b_1)`$, $`b_1>b`$. $`\psi\in C(a,b_1)`$ pues $`\psi`$ es solución, y una solución es derivable; $`(t,\psi(t))\in G`$ $`\forall t\in(a,b_1)`$ (esquema: $`a<b<b_1`$). Recordemos que en un punto interior una función continua tiene límite:
```math
\exists\lim_{t\to b-0}\psi(t)=\psi(b)=\lim_{t\to b-0}\varphi(t),
```
pues $`(t,\psi(t))\in G`$ $`\forall t\in(a,b)`$ ⟦A-L10P11⟧ $`\Rightarrow`$ $`(b,\psi(b))\in G`$; $`\beta=\psi(b)`$.

**(S) ($`\Leftarrow`$)** Por el [teorema de Picard](<../Conceptos/Teorema de Picard.md>) podemos resolver el problema de Cauchy con datos iniciales $`(b,\beta)\in G`$ ([L10, diap. 11](../Fuentes/Texto/Lec10-es.md#s11)) $`\Rightarrow`$ $`\varphi_1(t)`$ es solución del problema de Cauchy con datos iniciales $`(b,\beta)`$ en $`(a,b_2)\ni b`$ ⟦A-L10P12⟧. Consideremos
```math
\psi(t)=\begin{cases}\varphi(t),&t\in(a,b)\\ \varphi_1(t),&t\in[b,b_2)\end{cases}
```
Según nuestra definición $`\varphi\equiv\psi`$ $`\forall t\in(a,b)`$. Hay que mostrar que $`\psi`$ es solución del sistema en $`(a,b_2)`$, es decir, hay que comprobar que $`\psi\in C(a,b_2)`$. $`t\in(a,b)`$, $`t>t_0`$: $`\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds`$. ¡Pero en $`(a,b)`$ $`\varphi\equiv\psi`$! $`\Rightarrow`$ $`\psi(t)=x_0+\int_{t_0}^tf(s,\psi(s))ds`$ $`\Rightarrow`$ $`\psi`$ satisface la ecuación integral. Por otro lado, $`\psi\in C(a,b_2)`$, $`f\in C(a,b_2)`$ $`\Rightarrow`$ $`f(s,\psi(s))\in C(a,b_2)`$ $`\Rightarrow`$ $`\int_{t_0}^tf(s,\psi(s))ds\in C(a,b_2)`$. ([L10, diap. 12](../Fuentes/Texto/Lec10-es.md#s12))

Pasemos a $`\lim\limits_{t\to b}`$: $`\psi(b)=\beta=x_0+\int_{t_0}^bf(s,\psi(s))ds`$. Queda comprobar $`(b,b_2)`$ ⟦T-L10P13⟧. En $`(b,b_2)`$ $`\psi(t)\equiv\varphi_1(t)`$, y $`\varphi_1(t)`$ es solución del problema de Cauchy con datos iniciales $`(b,\beta)`$:
```math
\psi(t)=\varphi_1(t)=\beta+\int_b^tf(s,\varphi_1(s))ds=x_0+\int_{t_0}^bf(s,\psi(s))ds+\int_b^tf(s,\psi(s))ds=x_0+\int_{t_0}^tf(s,\psi(s))ds
```
$`\Rightarrow`$ $`\psi`$ es solución. ∎ ([L10, diap. 13](../Fuentes/Texto/Lec10-es.md#s13))

*Bloque de: [Condiciones necesarias y suficientes para prolongar una solución](<../Conceptos/Condiciones necesarias y suficientes para prolongar una solución.md#proof>)*

</details>

### Ejemplo

> [!TIP]
> **Observación (pizarra): cuándo una solución no puede prolongarse**
>
> Una solución no puede prolongarse si
> 1. $`(b,\varphi(b))`$ cae en la frontera del dominio;
> 2. no $`\exists`$ el límite $`\lim\limits_{t\to b-0}\varphi(t)`$ (figura: la curva oscila cada vez más rápido al acercarse a $`t=b`$).
>
> ([L10, diap. 14](../Fuentes/Texto/Lec10-es.md#s14))
>
> *Bloque de: [Condiciones necesarias y suficientes para prolongar una solución](<../Conceptos/Condiciones necesarias y suficientes para prolongar una solución.md#remark>)*

> [!IMPORTANT]
> **El intervalo de $`\varphi_1`$ en el pegado**
>
> En la pizarra el intervalo de la solución $`\varphi_1`$ y el dominio de continuidad de $`f`$ están escritos de forma imprecisa ⟦A-L10P12⟧; el paso al límite cuando $`t\to b`$ se da sin explicación ([L10, diap. 12](../Fuentes/Texto/Lec10-es.md#s12), [diap. 13](../Fuentes/Texto/Lec10-es.md#s13)).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 2.6.1.
2. (N): el límite en el punto $`b`$ mediante la continuidad de la prolongación.
3. (S): la solución del problema de Cauchy con datos iniciales $`(b,\beta)`$ por Picard.
4. Pegado $`\psi`$ y comprobación de la ecuación integral a la izquierda y a la derecha de $`b`$.
5. Observación: cuándo no es posible prolongar.

## Qué más pueden preguntar

- Observación: una solución no puede prolongarse si $`(b,\varphi(b))`$ está en la frontera de $`G`$ o si no hay límite ([L10, diap. 14](../Fuentes/Texto/Lec10-es.md#s14)).
- La definición de prolongación ([L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9)).

## Errores típicos

- Lapsus e imprecisiones en las pizarras: $`(b,b_1)`$ en lugar de $`(b,b_2)`$ ⟦T-L10P13⟧, los intervalos ⟦A-L10P11⟧ ([L10, diap. 13](../Fuentes/Texto/Lec10-es.md#s13), [diap. 11](../Fuentes/Texto/Lec10-es.md#s11)).
- Hacen falta las dos condiciones: la existencia del límite y $`(b,\beta)\in G`$ ([L10, diap. 10](../Fuentes/Texto/Lec10-es.md#s10)).

## Preguntas relacionadas

- [Q35 Prolongación de soluciones](<Q35 Prolongación de soluciones.md>) — Prolongación de soluciones.
- [Q37 Teorema de existencia de una solución completa](<Q37 Teorema de existencia de una solución completa.md>) — Teorema de existencia de una solución completa.
- [Q26 Teorema de Picard e inicio de su demostración](<Q26 Teorema de Picard e inicio de su demostración.md>) — Teorema de Picard y comienzo de su demostración.

## Tarjetas

#flashcards/ode

- **¿Criterio de prolongación de una solución a la derecha más allá de $`b`$ (teorema 2.6.1)?** — $`\exists\lim_{t\to b-0}\varphi(t)=\beta`$ y $`(b,\beta)\in G`$ ([L10, diap. 10](../Fuentes/Texto/Lec10-es.md#s10))

## Fuentes

- [L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9) · [transcripción Lec10, diapositiva 9](../Fuentes/Texto/Lec10-es.md#s9)
- [L10, diap. 10](../Fuentes/Texto/Lec10-es.md#s10) · [transcripción Lec10, diapositiva 10](../Fuentes/Texto/Lec10-es.md#s10)
- [L10, diap. 11](../Fuentes/Texto/Lec10-es.md#s11) · [transcripción Lec10, diapositiva 11](../Fuentes/Texto/Lec10-es.md#s11)
- [L10, diap. 12](../Fuentes/Texto/Lec10-es.md#s12) · [transcripción Lec10, diapositiva 12](../Fuentes/Texto/Lec10-es.md#s12)
- [L10, diap. 13](../Fuentes/Texto/Lec10-es.md#s13) · [transcripción Lec10, diapositiva 13](../Fuentes/Texto/Lec10-es.md#s13)
- [L10, diap. 14](../Fuentes/Texto/Lec10-es.md#s14) · [transcripción Lec10, diapositiva 14](../Fuentes/Texto/Lec10-es.md#s14)

Notas: [Prolongación de una solución](<../Conceptos/Prolongación de una solución.md>), [Condiciones necesarias y suficientes para prolongar una solución](<../Conceptos/Condiciones necesarias y suficientes para prolongar una solución.md>)
