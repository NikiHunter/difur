---
type: exam-question
id: Q47
number: 47
original: "Квазиодночлены и их линейная независимость."
topic: "[[Cuasimonomio]]"
tags: [exam, ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=8]]", "[[Lec13-es#^s8]]", "[[Lec13.pdf#page=11]]", "[[Lec13-es#^s11]]"]
prereqs: ["[[Cuasimonomio]]", "[[Lema de la independencia lineal de los cuasimonomios]]"]
status: draft
confidence: low
time_to_answer: "3 min"
---
# Q47. Cuasimonomios y su independencia lineal.

> [!abstract] Respuesta en 30 segundos
> Un cuasimonomio es una función $t^ke^{\lambda t}$ ([[Lec13.pdf#page=11|L13, diap. 11]]). Lema 3.3.3: para un conjunto de pares distintos $(k_1,\lambda_1),\dots,(k_m,\lambda_m)$, $k_i\ge0$, las funciones $t^{k_1}e^{\lambda_1t},\dots,t^{k_m}e^{\lambda_mt}$ son linealmente independientes en $\mathbb{R}$; la idea de la demostración es la inducción sobre el número de valores distintos $\lambda$ del conjunto ([[Lec13.pdf#page=11|L13, diap. 11]]).

## Respuesta detallada

### Definiciones

![[Cuasimonomio#^def]]

### Teorema

![[Lema de la independencia lineal de los cuasimonomios#^thm]]

### Demostración

![[Lema de la independencia lineal de los cuasimonomios#^idea]]

> [!gap] Demostración del lema 3.3.3
> Solo se da la idea: inducción sobre el número $S$ de $\lambda$ distintos del conjunto ([[Lec13.pdf#page=11|L13, diap. 11]]).

## Esquema de la respuesta (qué decir, por orden)

1. Definición 3.3.2.
2. De dónde salen: una raíz $\lambda_i$ de multiplicidad $k_i$.
3. Lema 3.3.3.
4. La idea de la demostración (inducción sobre el número de $\lambda$ distintos).

## Qué más pueden preguntar

- De dónde salen los cuasimonomios: una raíz $\lambda_i$ de multiplicidad $k_i$ da $e^{\lambda_it},\dots,t^{k_i-1}e^{\lambda_it}$ ([[Lec13.pdf#page=11|L13, diap. 11]]).
- El lema 3.3.2 sobre una raíz múltiple ([[Lec13.pdf#page=8|L13, diap. 8]]).

## Errores típicos

- Los pares $(k_i,\lambda_i)$ son distintos, $k_i\geqslant0$ (la capa de texto del PDF da «$k_i>0$», la imagen muestra $\geqslant$) ([[Lec13.pdf#page=11|L13, diap. 11]]).

## Preguntas relacionadas

- [[Q46 Polinomio característico y sus raíces]] — El polinomio característico y sus raíces.
- [[Q49 Justificación del método de Euler]] — Justificación del método de Euler.

## Tarjetas

#flashcards/ode

¿Lema 3.3.3 de los cuasimonomios?::Para pares distintos $(k_i,\lambda_i)$, $k_i\ge0$, las funciones $t^{k_i}e^{\lambda_it}$ son linealmente independientes en $\mathbb{R}$ ([[Lec13.pdf#page=11|L13, diap. 11]])

## Fuentes

- [[Lec13.pdf#page=8|L13, diap. 8]] · [[Lec13-es#^s8|transcripción Lec13, diapositiva 8]]
- [[Lec13.pdf#page=11|L13, diap. 11]] · [[Lec13-es#^s11|transcripción Lec13, diapositiva 11]]

Notas: [[Cuasimonomio]], [[Lema de la independencia lineal de los cuasimonomios]]
