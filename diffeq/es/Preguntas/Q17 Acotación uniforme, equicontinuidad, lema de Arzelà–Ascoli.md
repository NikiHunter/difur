---
type: exam-question
id: Q17
number: 17
original: "Равномерная ограниченность и равностепенная непрерывность. Лемма Арцела-Асколи."
topic: "[[Acotación uniforme y equicontinuidad]]"
tags: [exam, ode/peano]
sources: ["[[Lec05.pdf#page=13]]", "[[Lec05-es#^s13]]", "[[Lec05.pdf#page=14]]", "[[Lec05-es#^s14]]", "[[Lec05.pdf#page=15]]", "[[Lec05-es#^s15]]"]
prereqs: ["[[Acotación uniforme y equicontinuidad]]", "[[Lema de Arzelà–Ascoli]]"]
status: draft
confidence: medium
time_to_answer: "4 min"
---
# Q17. Acotación uniforme y equicontinuidad. Lema de Arzelà–Ascoli.

> [!abstract] Respuesta en 30 segundos
> $\{g_n\}$ es uniformemente acotada en $[\alpha,\beta]$ si $\exists N>0$: $|g_n(t)|\le N$ $\forall n,\forall t$; es equicontinua si $\forall\varepsilon>0\ \exists\delta>0$: $|t-t'|<\delta\Rightarrow|g_n(t)-g_n(t')|\le\varepsilon$ para todos los $n$ a la vez ([[Lec05.pdf#page=13|L5, diap. 13]]). Lema de Arzelà–Ascoli 1.4.4: una sucesión uniformemente acotada y equicontinua en $[\alpha,\beta]$ tiene una subsucesión uniformemente convergente ([[Lec05.pdf#page=14|L5, diap. 14]]).

## Respuesta detallada

### Definiciones

![[Acotación uniforme y equicontinuidad#^def]]

![[Acotación uniforme y equicontinuidad#^def2]]

### Teorema

![[Lema de Arzelà–Ascoli#^thm]]

> [!gap] Demostración del lema de Arzelà–Ascoli
> Las diapositivas dan el lema sin demostración ([[Lec05.pdf#page=14|L5, diap. 14]]).

## Esquema de la respuesta (qué decir, por orden)

1. Definición 1.4.2 (una misma constante $N$ para todos los $n$ y $t$).
2. Definición 1.4.3 (un mismo $\delta$ para todos los $n$).
3. El lema de Arzelà–Ascoli.
4. Dónde se usa: en la demostración del teorema de Peano.

## Qué más pueden preguntar

- Aplicación a las poligonales de Euler: lema 1.4.5, Q18 ([[Lec05.pdf#page=15|L5, diap. 15]]).

## Errores típicos

- En la equicontinuidad $\delta$ no depende de $n$ ([[Lec05.pdf#page=13|L5, diap. 13]]).
- El lema da la convergencia de una subsucesión, no de toda la sucesión ([[Lec05.pdf#page=14|L5, diap. 14]]).

## Preguntas relacionadas

- [[Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler]] — Acotación uniforme y equicontinuidad de las poligonales de Euler.
- [[Q19 Conclusión de la demostración del teorema de Peano]] — Final de la demostración del teorema de Peano.

## Tarjetas

#flashcards/ode

¿Acotación uniforme de una sucesión $\{g_n\}$?::$\exists N>0$: $|g_n(t)|\le N$ $\forall n$, $\forall t\in[\alpha,\beta]$ ([[Lec05.pdf#page=13|L5, diap. 13]])
¿Equicontinuidad de $\{g_n\}$?::$\forall\varepsilon>0\ \exists\delta>0$: $\forall n$, $|t-t'|<\delta\Rightarrow|g_n(t)-g_n(t')|\le\varepsilon$ ([[Lec05.pdf#page=13|L5, diap. 13]])
¿El lema de Arzelà–Ascoli?::Una sucesión uniformemente acotada y equicontinua en $[\alpha,\beta]$ tiene una subsucesión uniformemente convergente ([[Lec05.pdf#page=14|L5, diap. 14]])

## Fuentes

- [[Lec05.pdf#page=13|L5, diap. 13]] · [[Lec05-es#^s13|transcripción Lec05, diapositiva 13]]
- [[Lec05.pdf#page=14|L5, diap. 14]] · [[Lec05-es#^s14|transcripción Lec05, diapositiva 14]]
- [[Lec05.pdf#page=15|L5, diap. 15]] · [[Lec05-es#^s15|transcripción Lec05, diapositiva 15]]

Notas: [[Acotación uniforme y equicontinuidad]], [[Lema de Arzelà–Ascoli]]
