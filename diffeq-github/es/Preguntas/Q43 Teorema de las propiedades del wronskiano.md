---
id: Q43
type: exam-question
number: 43
original: Теорема о свойствах определителя Вронского.
status: draft
confidence: high
time_to_answer: 10 min
tags:
- exam
- ode/linear-homogeneous
---
# Q43. Teorema de las propiedades del determinante de Wronski.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q43 Teorema de las propiedades del wronskiano.md`](<../../../diffeq/es/Preguntas/Q43 Teorema de las propiedades del wronskiano.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 3.2.2: para soluciones $`x_1,\dots,x_n`$ de una EDLH-$`n`$ son equivalentes: (1) la dependencia lineal en $`(a,b)`$, (2) $`\mathcal W\equiv0`$ en $`(a,b)`$, (3) $`\mathcal W(t_0)=0`$ en un punto; el corolario 3.2.2 dice lo mismo para la independencia y $`\mathcal W\neq0`$ ([L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8)). (1)⇒(2): una solución no trivial de un sistema algebraico homogéneo ⇒ su determinante es 0 ([L12, diap. 9](../Fuentes/Texto/Lec12-es.md#s9), [diap. 10](../Fuentes/Texto/Lec12-es.md#s10)); (3)⇒(1): unos $`\tilde C_i`$ no triviales del sistema en $`t_0`$ dan una solución con datos iniciales nulos, que por el teorema de unicidad es $`\equiv0`$ ([L12, diap. 11](../Fuentes/Texto/Lec12-es.md#s11), [diap. 12](../Fuentes/Texto/Lec12-es.md#s12)).

## Respuesta detallada

### Definiciones

> **Definición 3.2.1**
>
> La función escalar
> ```math
> \mathcal{W}(t):=\begin{vmatrix}x_1(t)&\dots&x_n(t)\\ x_1'(t)&\dots&x_n'(t)\\ \vdots&\vdots&\vdots\\ x_1^{(n-1)}(t)&\dots&x_n^{(n-1)}(t)\end{vmatrix}
> ```
> se llama **determinante de Wronski** o **wronskiano** de nuestro sistema de ecuaciones. ([L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7))
>
> *Bloque de: [Wronskiano](../Conceptos/Wronskiano.md#def)*

### Teorema

> **Teorema 3.2.2**
>
> Los tres enunciados siguientes son equivalentes:
> 1. $`x_1(t),\dots,x_n(t)`$ son linealmente dependientes $`(a,b)`$.
> 2. $`\mathcal{W}(t)\equiv0`$ $`\forall t\in(a,b)`$.
> 3. $`\exists\,t_0\in(a,b)`$: $`\mathcal{W}(t_0)=0`$.
>
> ([L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8))
>
> *Bloque de: [Teorema de las propiedades del wronskiano](<../Conceptos/Teorema de las propiedades del wronskiano.md#thm>)*

> **Corolario 3.2.2**
>
> Los tres enunciados siguientes son equivalentes:
> 1. $`x_1(t),\dots,x_n(t)`$ son linealmente independientes $`(a,b)`$.
> 2. $`\exists\,t_0\in(a,b)`$: $`\mathcal{W}(t_0)\neq0`$.
> 3. $`\mathcal{W}(t)\neq0`$ $`\forall t\in(a,b)`$.
>
> ([L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8))
>
> *Bloque de: [Teorema de las propiedades del wronskiano](<../Conceptos/Teorema de las propiedades del wronskiano.md#cor>)*

### Demostración

<details>
<summary><b>Demostración (pizarras): ① ⇒ ② ⇒ ③ ⇒ ①, «② ⇒ ③ es evidente»</b></summary>

**① ⇒ ②.** $`x_1(t),\dots,x_n(t)`$ son linealmente dependientes en $`(a,b)`$ $`\Rightarrow`$ $`\exists\,C_1,\dots,C_n\in\mathbb{R}`$ tales que $`|C_1|+\dots+|C_n|\neq0`$ y
```math
(*)\quad\begin{cases}C_1x_1(t)+C_2x_2(t)+\dots+C_nx_n(t)=0\quad\forall t\in(a,b)\\ C_1x_1'(t)+C_2x_2'(t)+\dots+C_nx_n'(t)=0\\ \dots\dots\dots\\ C_1x_1^{(n-1)}(t)+\dots+C_nx_n^{(n-1)}(t)=0\end{cases}
```
([L12, diap. 9](../Fuentes/Texto/Lec12-es.md#s9))

Consideremos el sistema $`(*)`$ como un sistema de ecuaciones algebraicas lineales homogéneas con incógnitas $`C_1,\dots,C_n`$. Sabemos: $`C_1,\dots,C_n`$ existen y a la vez $`\neq0`$ (pues $`|C_1|+\dots+|C_n|\neq0`$ ⟦T-L12P10⟧) $`\Rightarrow`$ el determinante de la matriz de los coeficientes de $`C_1,\dots,C_n`$ es igual a $`0`$ $`\Rightarrow`$ $`\mathcal{W}(t)=0`$ $`\forall t\in(a,b)`$.

**③ ⇒ ①.** Consideremos el sistema algebraico
```math
(**)\quad\begin{cases}C_1x_1(t_0)+\dots+C_nx_n(t_0)=0\\ C_1x_1'(t_0)+\dots+C_nx_n'(t_0)=0\\ \dots\dots\dots\\ C_1x_1^{(n-1)}(t_0)+\dots+C_nx_n^{(n-1)}(t_0)=0\end{cases}
```
([L12, diap. 10](../Fuentes/Texto/Lec12-es.md#s10))

Se sabe que $`\mathcal{W}(t_0)=0`$ $`\Rightarrow`$ $`\exists\,\tilde C_1,\dots,\tilde C_n`$: $`|\tilde C_1|+\dots+|\tilde C_n|\neq0`$, que forman una solución del sistema $`(**)`$. Consideremos $`x(t)=\tilde C_1x_1(t)+\dots+\tilde C_nx_n(t)`$:
1. $`x(t)`$ es solución de la EDLH-$`n`$;
2. $`x(t_0)=\tilde C_1x_1(t_0)+\dots+\tilde C_nx_n(t_0)=0`$ según ③, $`x'(t_0)=0`$, …, $`x^{(n-1)}(t_0)=0`$.

Pero, por otro lado, $`x^*(t)\equiv0`$ es solución de la EDLH-$`n`$. Comparemos $`x(t)`$ y $`x^*(t)`$. ([L12, diap. 11](../Fuentes/Texto/Lec12-es.md#s11))

Observemos que $`x^*(t_0)=0`$, $`(x^*)'(t_0)=0`$, …, $`(x^*)^{(n-1)}(t_0)=0`$ $`\Rightarrow`$ por el teorema de unicidad del problema de Cauchy con datos iniciales $`(t_0,0,\dots,0)`$ $`\Rightarrow`$ $`x(t)\equiv x^*(t)=0`$ $`\Rightarrow`$ $`\tilde C_1x_1(t)+\dots+\tilde C_nx_n(t)\equiv0`$ en $`(a,b)`$, $`|\tilde C_1|+\dots+|\tilde C_n|\neq0`$ $`\Rightarrow`$ $`x_1(t),\dots,x_n(t)`$ son linealmente dependientes. ∎

**El corolario 3.2.2** se sigue de que las negaciones de enunciados equivalentes también son equivalentes. ∎ ([L12, diap. 12](../Fuentes/Texto/Lec12-es.md#s12))

*Bloque de: [Teorema de las propiedades del wronskiano](<../Conceptos/Teorema de las propiedades del wronskiano.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. Enunciado: tres enunciados equivalentes; el esquema ① ⇒ ② ⇒ ③ ⇒ ①.
2. ① ⇒ ②: el sistema algebraico para $`C_i`$ en cada punto.
3. ② ⇒ ③ es evidente.
4. ③ ⇒ ①: la solución $`x=\sum\tilde C_ix_i`$ con datos iniciales nulos, comparación con $`x^*\equiv0`$, unicidad.
5. Corolario 3.2.2: las negaciones.

## Qué más pueden preguntar

- El análogo para sistemas es el teorema 4.2.2 ([L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11)).
- Aplicación: un SFS mediante $`\mathcal W(t_0)=1`$ ([L12, diap. 14](../Fuentes/Texto/Lec12-es.md#s14)).

## Errores típicos

- El paso clave es ③ ⇒ ① con el teorema de unicidad ([L12, diap. 12](../Fuentes/Texto/Lec12-es.md#s12)).
- Lapsus en la pizarra $`|C_1|+\dots+|C_n|\ge0`$: debería ser $`\neq0`$ ⟦T-L12P10⟧ ([L12, diap. 10](../Fuentes/Texto/Lec12-es.md#s10)).
- El teorema trata de soluciones de una EDLH-$`n`$: la definición 3.2.1 introduce el wronskiano para soluciones ([L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7)).

## Preguntas relacionadas

- [Q42 Wronskiano](<Q42 Wronskiano.md>) — El determinante de Wronski.
- [Q44 Sistema fundamental de soluciones y el teorema de su existencia](<Q44 Sistema fundamental de soluciones y el teorema de su existencia.md>) — Sistema fundamental de soluciones. Teorema de existencia de un SFS.
- [Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo](<Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md>) — Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.

## Tarjetas

#flashcards/ode

- **¿Teorema 3.2.2 (el wronskiano)?** — Para soluciones de una EDLH-$`n`$: linealmente dependientes ⇔ $`\mathcal W\equiv0`$ ⇔ $`\mathcal W(t_0)=0`$ en un punto ([L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8))
- **¿Cómo se demuestra ③ ⇒ ① en el teorema 3.2.2?** — La solución $`\sum\tilde C_ix_i`$ con datos iniciales nulos en $`t_0`$ coincide con $`x^*\equiv0`$ por el teorema de unicidad ([L12, diap. 12](../Fuentes/Texto/Lec12-es.md#s12))

## Fuentes

- [L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7) · [transcripción Lec12, diapositiva 7](../Fuentes/Texto/Lec12-es.md#s7)
- [L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8) · [transcripción Lec12, diapositiva 8](../Fuentes/Texto/Lec12-es.md#s8)
- [L12, diap. 9](../Fuentes/Texto/Lec12-es.md#s9) · [transcripción Lec12, diapositiva 9](../Fuentes/Texto/Lec12-es.md#s9)
- [L12, diap. 10](../Fuentes/Texto/Lec12-es.md#s10) · [transcripción Lec12, diapositiva 10](../Fuentes/Texto/Lec12-es.md#s10)
- [L12, diap. 11](../Fuentes/Texto/Lec12-es.md#s11) · [transcripción Lec12, diapositiva 11](../Fuentes/Texto/Lec12-es.md#s11)
- [L12, diap. 12](../Fuentes/Texto/Lec12-es.md#s12) · [transcripción Lec12, diapositiva 12](../Fuentes/Texto/Lec12-es.md#s12)
- [L12, diap. 14](../Fuentes/Texto/Lec12-es.md#s14) · [transcripción Lec12, diapositiva 14](../Fuentes/Texto/Lec12-es.md#s14)
- [L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11) · [transcripción Lec15, diapositiva 11](../Fuentes/Texto/Lec15-es.md#s11)

Notas: [Wronskiano](../Conceptos/Wronskiano.md), [Teorema de las propiedades del wronskiano](<../Conceptos/Teorema de las propiedades del wronskiano.md>)
