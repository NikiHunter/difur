---
id: Q16
type: exam-question
number: 16
original: Лемма о неравенстве для ломаных Эйлера.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/peano
---
# Q16. Lema de la desigualdad para las poligonales de Euler.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q16 Lema de la desigualdad para poligonales de Euler.md`](<../../../diffeq/es/Preguntas/Q16 Lema de la desigualdad para poligonales de Euler.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Lema 1.4.3: si el diámetro de la partición es $`\max|t_{m+1}-t_m|<\delta`$ (δ elegido según ε), entonces para la poligonal de Euler $`|g'(t)-f(t,g(t))|<\varepsilon`$ en $`[t_0,t_0+h]`$ ([L5, diap. 11](../Fuentes/Texto/Lec05-es.md#s11)). Demostración: $`f`$ es uniformemente continua en el compacto $`R`$; tomamos $`\delta=\min\{\Delta,\frac\Delta M\}`$; para $`t\in[t_m,t_{m+1})`$ $`|t-t_m|<\Delta`$ y $`|g(t)-g(t_m)|\le M\delta\le\Delta`$, de donde $`|f(t_m,g(t_m))-f(t,g(t))|<\varepsilon`$ ([L5, diap. 12](../Fuentes/Texto/Lec05-es.md#s12)).

## Respuesta detallada

### Teorema

> **Lema 1.4.3**
>
> Sea $`\forall\varepsilon>0`$ $`\exists\delta>0`$ tal que para la partición
> ```math
> t_0<t_1<\dots<t_k=t_0+h
> ```
> se cumple la desigualdad
> ```math
> \max|t_{m+1}-t_m|<\delta,\qquad m=0,\dots,k-1.
> ```
> Entonces para la poligonal de Euler construida sobre esta partición se cumple la desigualdad
> ```math
> |g'(t)-f(t,g(t))|<\varepsilon,\qquad t\in[t_0,t_0+h].
> ```
> ([L5, diap. 11](../Fuentes/Texto/Lec05-es.md#s11))
>
> *Bloque de: [Lema de la desigualdad para poligonales de Euler](<../Conceptos/Lema de la desigualdad para poligonales de Euler.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

$`f\in C(R)`$, $`R\subset G`$, $`R`$ es un conjunto cerrado y acotado $`\Rightarrow`$ $`f`$ es uniformemente continua en $`R`$
```math
\Rightarrow\ \forall\varepsilon>0\ \exists\Delta>0:\ \forall(t,x)\in R,\ (t',x')\in R\quad
\begin{cases}|t-t'|<\Delta\\ |x-x'|<\Delta\end{cases}\Rightarrow\ |f(t,x)-f(t',x')|<\varepsilon.
```
Consideremos ahora $`\delta=\min\Bigl\{\Delta,\dfrac{\Delta}{M}\Bigr\}`$; $`t\in[t_0,t_0+h]`$ $`\Rightarrow`$ $`t\in[t_m,t_{m+1})`$; $`g'(t)=f(t_m,g(t_m))`$;
```math
|g'(t)-f(t,g(t))|=|f(t_m,g(t_m))-f(t,g(t))|;
```
$`|t-t_m|<\delta\le\Delta`$ por la hipótesis del lema;
```math
|g(t)-g(t_m)|=|\underbrace{f(t_m,g(t_m))}_{(t_m,g(t_m))\in R}|\cdot|t-t_m|\le M\cdot\delta\le M\cdot\frac{\Delta}{M}=\Delta
```
$`\Rightarrow`$ $`|g'(t)-f(t,g(t))|=|f(t_m,g(t_m))-f(t,g(t))|<\varepsilon`$ ⟦T-L05P12⟧. ∎ ([L5, diap. 12](../Fuentes/Texto/Lec05-es.md#s12))

*Bloque de: [Lema de la desigualdad para poligonales de Euler](<../Conceptos/Lema de la desigualdad para poligonales de Euler.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del lema 1.4.3.
2. Continuidad uniforme de $`f`$ en el compacto $`R`$: elección de $`\Delta`$ para $`\varepsilon`$.
3. $`\delta=\min\{\Delta,\Delta/M\}`$.
4. Las estimaciones $`|t-t_m|<\Delta`$ y $`|g(t)-g(t_m)|\le\Delta`$ ⇒ la desigualdad.

## Qué más pueden preguntar

- Cómo se aplica: poligonales $`g_n`$ con $`|g_n'-f|<\frac1n`$ ([L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15)).
- Por qué $`f`$ es uniformemente continua: $`R`$ es un conjunto cerrado y acotado ([L5, diap. 12](../Fuentes/Texto/Lec05-es.md#s12)).

## Errores típicos

- En la última línea de la pizarra aparece $`|g'(t_m)-f(t,g(t))|`$; lo correcto es $`g'(t)`$ ⟦T-L05P12⟧ ([L5, diap. 12](../Fuentes/Texto/Lec05-es.md#s12)).
- $`\delta`$ en la pizarra es $`\min\{\Delta,\frac\Delta M\}`$ (la transcripción de la parte 1 pone por error $`\min\{h,\frac\Delta M\}`$) ([L5, diap. 12](../Fuentes/Texto/Lec05-es.md#s12)).

## Preguntas relacionadas

- [Q15 Poligonales de Euler y el lema de sus propiedades](<Q15 Poligonales de Euler y el lema de sus propiedades.md>) — Poligonales de Euler. Lema sobre las propiedades de las poligonales de Euler.
- [Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli](<Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli.md>) — Acotación uniforme y equicontinuidad. Lema de Arzelà–Ascoli.
- [Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler](<Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler.md>) — Acotación uniforme y equicontinuidad de las poligonales de Euler.

## Tarjetas

#flashcards/ode

- **¿Cómo se elige $`\delta`$ en el lema 1.4.3?** — $`\delta=\min\{\Delta,\Delta/M\}`$, donde $`\Delta`$ procede de la continuidad uniforme de $`f`$ en $`R`$ para el $`\varepsilon`$ dado ([L5, diap. 12](../Fuentes/Texto/Lec05-es.md#s12))

## Fuentes

- [L5, diap. 11](../Fuentes/Texto/Lec05-es.md#s11) · [transcripción Lec05, diapositiva 11](../Fuentes/Texto/Lec05-es.md#s11)
- [L5, diap. 12](../Fuentes/Texto/Lec05-es.md#s12) · [transcripción Lec05, diapositiva 12](../Fuentes/Texto/Lec05-es.md#s12)
- [L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15) · [transcripción Lec05, diapositiva 15](../Fuentes/Texto/Lec05-es.md#s15)

Notas: [Lema de la desigualdad para poligonales de Euler](<../Conceptos/Lema de la desigualdad para poligonales de Euler.md>)
