---
type: exam-question
id: Q16
number: 16
original: "Лемма о неравенстве для ломаных Эйлера."
topic: "[[Lema de la desigualdad para poligonales de Euler]]"
tags: [exam, ode/peano]
sources: ["[[Lec05.pdf#page=11]]", "[[Lec05-es#^s11]]", "[[Lec05.pdf#page=12]]", "[[Lec05-es#^s12]]", "[[Lec05.pdf#page=15]]", "[[Lec05-es#^s15]]"]
prereqs: ["[[Lema de la desigualdad para poligonales de Euler]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q16. Lema de la desigualdad para las poligonales de Euler.

> [!abstract] Respuesta en 30 segundos
> Lema 1.4.3: si el diámetro de la partición es $\max|t_{m+1}-t_m|<\delta$ (δ elegido según ε), entonces para la poligonal de Euler $|g'(t)-f(t,g(t))|<\varepsilon$ en $[t_0,t_0+h]$ ([[Lec05.pdf#page=11|L5, diap. 11]]). Demostración: $f$ es uniformemente continua en el compacto $R$; tomamos $\delta=\min\{\Delta,\frac\Delta M\}$; para $t\in[t_m,t_{m+1})$ $|t-t_m|<\Delta$ y $|g(t)-g(t_m)|\le M\delta\le\Delta$, de donde $|f(t_m,g(t_m))-f(t,g(t))|<\varepsilon$ ([[Lec05.pdf#page=12|L5, diap. 12]]).

## Respuesta detallada

### Teorema

![[Lema de la desigualdad para poligonales de Euler#^thm]]

### Demostración

![[Lema de la desigualdad para poligonales de Euler#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del lema 1.4.3.
2. Continuidad uniforme de $f$ en el compacto $R$: elección de $\Delta$ para $\varepsilon$.
3. $\delta=\min\{\Delta,\Delta/M\}$.
4. Las estimaciones $|t-t_m|<\Delta$ y $|g(t)-g(t_m)|\le\Delta$ ⇒ la desigualdad.

## Qué más pueden preguntar

- Cómo se aplica: poligonales $g_n$ con $|g_n'-f|<\frac1n$ ([[Lec05.pdf#page=15|L5, diap. 15]]).
- Por qué $f$ es uniformemente continua: $R$ es un conjunto cerrado y acotado ([[Lec05.pdf#page=12|L5, diap. 12]]).

## Errores típicos

- En la última línea de la pizarra aparece $|g'(t_m)-f(t,g(t))|$; lo correcto es $g'(t)$ ⟦T-L05P12⟧ ([[Lec05.pdf#page=12|L5, diap. 12]]).
- $\delta$ en la pizarra es $\min\{\Delta,\frac\Delta M\}$ (la transcripción de la parte 1 pone por error $\min\{h,\frac\Delta M\}$) ([[Lec05.pdf#page=12|L5, diap. 12]]).

## Preguntas relacionadas

- [[Q15 Poligonales de Euler y el lema de sus propiedades]] — Poligonales de Euler. Lema sobre las propiedades de las poligonales de Euler.
- [[Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli]] — Acotación uniforme y equicontinuidad. Lema de Arzelà–Ascoli.
- [[Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler]] — Acotación uniforme y equicontinuidad de las poligonales de Euler.

## Tarjetas

#flashcards/ode

¿Cómo se elige $\delta$ en el lema 1.4.3?::$\delta=\min\{\Delta,\Delta/M\}$, donde $\Delta$ procede de la continuidad uniforme de $f$ en $R$ para el $\varepsilon$ dado ([[Lec05.pdf#page=12|L5, diap. 12]])

## Fuentes

- [[Lec05.pdf#page=11|L5, diap. 11]] · [[Lec05-es#^s11|transcripción Lec05, diapositiva 11]]
- [[Lec05.pdf#page=12|L5, diap. 12]] · [[Lec05-es#^s12|transcripción Lec05, diapositiva 12]]
- [[Lec05.pdf#page=15|L5, diap. 15]] · [[Lec05-es#^s15|transcripción Lec05, diapositiva 15]]

Notas: [[Lema de la desigualdad para poligonales de Euler]]
