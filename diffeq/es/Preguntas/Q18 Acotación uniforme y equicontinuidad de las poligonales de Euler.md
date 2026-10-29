---
type: exam-question
id: Q18
number: 18
original: "Равномерная ограниченность и равностепенная непрерывность ломаных Эйлера."
topic: "[[Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler]]"
tags: [exam, ode/peano]
sources: ["[[Lec05.pdf#page=10]]", "[[Lec05-es#^s10]]", "[[Lec05.pdf#page=13]]", "[[Lec05-es#^s13]]", "[[Lec05.pdf#page=15]]", "[[Lec05-es#^s15]]", "[[Lec05.pdf#page=16]]", "[[Lec05-es#^s16]]"]
prereqs: ["[[Acotación uniforme y equicontinuidad]]", "[[Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q18. Acotación uniforme y equicontinuidad de las poligonales de Euler.

> [!abstract] Respuesta en 30 segundos
> Para cada $n$ construimos en $[t_0,t_0+h]$ la poligonal de Euler $g_n$ con $|g_n'(t)-f(t,g_n(t))|<\frac1n$; lema 1.4.5: $\{g_n\}$ es uniformemente acotada y equicontinua ([[Lec05.pdf#page=15|L5, diap. 15]]). Acotación: $(t,g_n(t))\in R$ ⇒ $|g_n(t)|\le|x_0|+b=:N$; equicontinuidad: $|g_n(t)-g_n(t')|=|\int_t^{t'}g_n'(s)ds|\le M|t-t'|\le\varepsilon$ para $\delta=\frac\varepsilon M$ ([[Lec05.pdf#page=16|L5, diap. 16]]).

## Respuesta detallada

### Definiciones

![[Acotación uniforme y equicontinuidad#^def]]

![[Acotación uniforme y equicontinuidad#^def2]]

### Teorema

![[Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler#^thm]]

### Demostración

![[Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. La sucesión de poligonales $g_n$ con $|g_n'-f|<1/n$ (por el lema 1.4.3).
2. Acotación: $N=|x_0|+b$.
3. Equicontinuidad: $\delta=\varepsilon/M$ y la estimación de la integral de $g_n'$.
4. A continuación, el lema de Arzelà–Ascoli.

## Qué más pueden preguntar

- Después, por el lema de Arzelà–Ascoli se extrae $g_{n_p}\rightrightarrows\varphi$ ([[Lec05.pdf#page=15|L5, diap. 15]]).
- Por qué $|g_n'|\le M$: los puntos de la poligonal están en $R$ (lema 1.4.2) ([[Lec05.pdf#page=10|L5, diap. 10]]).

## Errores típicos

- Al final del punto 2 la pizarra dice «queda demostrada la acotación uniforme»; por el sentido es la equicontinuidad ⟦F-L05P16⟧ ([[Lec05.pdf#page=16|L5, diap. 16]]).
- La acotación se deduce de $(t,g_n(t))\in R$, no de una estimación de la derivada ([[Lec05.pdf#page=16|L5, diap. 16]]).

## Preguntas relacionadas

- [[Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli]] — Acotación uniforme y equicontinuidad. Lema de Arzelà–Ascoli.
- [[Q15 Poligonales de Euler y el lema de sus propiedades]] — Poligonales de Euler. Lema sobre las propiedades de las poligonales de Euler.
- [[Q19 Conclusión de la demostración del teorema de Peano]] — Final de la demostración del teorema de Peano.

## Tarjetas

#flashcards/ode

¿La constante $N$ del lema 1.4.5?::$N=|x_0|+b$, pues $(t,g_n(t))\in R$ ⇒ $|g_n(t)-x_0|\le b$ ([[Lec05.pdf#page=16|L5, diap. 16]])
¿Qué $\delta$ se toma para la equicontinuidad de las poligonales?::$\delta=\varepsilon/M$: $|g_n(t)-g_n(t')|\le M|t-t'|\le\varepsilon$ ([[Lec05.pdf#page=16|L5, diap. 16]])

## Fuentes

- [[Lec05.pdf#page=10|L5, diap. 10]] · [[Lec05-es#^s10|transcripción Lec05, diapositiva 10]]
- [[Lec05.pdf#page=13|L5, diap. 13]] · [[Lec05-es#^s13|transcripción Lec05, diapositiva 13]]
- [[Lec05.pdf#page=15|L5, diap. 15]] · [[Lec05-es#^s15|transcripción Lec05, diapositiva 15]]
- [[Lec05.pdf#page=16|L5, diap. 16]] · [[Lec05-es#^s16|transcripción Lec05, diapositiva 16]]

Notas: [[Acotación uniforme y equicontinuidad]], [[Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler]]
