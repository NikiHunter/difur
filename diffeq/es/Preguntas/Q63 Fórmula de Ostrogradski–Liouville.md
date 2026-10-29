---
type: exam-question
id: Q63
number: 63
original: "Формула Остроградского-Лиувилля."
topic: "[[Fórmula de Ostrogradski–Liouville]]"
tags: [exam, ode/liouville]
sources: ["[[Lec15.pdf#page=11]]", "[[Lec15-es#^s11]]", "[[Lec16.pdf#page=4]]", "[[Lec16-es#^s4]]", "[[Lec16.pdf#page=5]]", "[[Lec16-es#^s5]]", "[[Lec16.pdf#page=6]]", "[[Lec16-es#^s6]]", "[[Lec16.pdf#page=7]]", "[[Lec16-es#^s7]]", "[[Lec16.pdf#page=8]]", "[[Lec16-es#^s8]]", "[[Lec16.pdf#page=9]]", "[[Lec16-es#^s9]]", "[[Lec16.pdf#page=10]]", "[[Lec16-es#^s10]]", "[[Lec16.pdf#page=11]]", "[[Lec16-es#^s11]]", "[[Lec16.pdf#page=12]]", "[[Lec16-es#^s12]]", "[[Lec16.pdf#page=13]]", "[[Lec16-es#^s13]]", "[[Lec16.pdf#page=14]]", "[[Lec16-es#^s14]]"]
prereqs: ["[[Traza de una matriz]]", "[[Determinante de soluciones de un sistema lineal homogéneo]]", "[[Fórmula de Ostrogradski–Liouville]]"]
status: draft
confidence: medium
time_to_answer: "8 min"
---
# Q63. La fórmula de Ostrogradski–Liouville.

> [!abstract] Respuesta en 30 segundos
> Para $n$ soluciones del sistema $\frac{dx}{dt}=\mathbb{P}(t)x$, $W(t)=\det(\varphi_1\ \dots\ \varphi_n)$ y $\mathrm{Sp}\,\mathbb{P}=p_{11}+\dots+p_{nn}$ ([[Lec16.pdf#page=4|L16, diap. 4]]): $W(t)=W(t_0)e^{\int_{t_0}^t\mathrm{Tr}\,\mathbb{P}(\tau)d\tau}$ (teorema 4.5.1; en la diapositiva el límite superior es $t_1$ ⟦T-L16P05⟧) ([[Lec16.pdf#page=5|L16, diap. 5]]). Por el lema 4.5.1, $W'$ es una suma de $n$ determinantes; en el $k$-ésimo, restando filas queda $p_{kk}W$, de donde $W'=(\mathrm{Sp}\,\mathbb{P})W$ ([[Lec16.pdf#page=8|L16, diap. 8]], [[Lec16.pdf#page=10|diap. 10]]); para una EDLH-$n$ $\mathrm{Sp}\,\mathbb{P}=-p_1$ y $\mathcal W(t)=\mathcal W(t_0)e^{-\int_{t_0}^tp_1dt}$ ([[Lec16.pdf#page=13|L16, diap. 13]], [[Lec16.pdf#page=14|diap. 14]]).

## Respuesta detallada

### Definiciones

![[Traza de una matriz#^def]]

![[Determinante de soluciones de un sistema lineal homogéneo#^def]]

### Teorema

![[Fórmula de Ostrogradski–Liouville#^thm]]

![[Fórmula de Ostrogradski–Liouville#^cor]]

### Demostración

![[Fórmula de Ostrogradski–Liouville#^proof]]

> [!gap] División entre $W$
> El paso $\frac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt$ supone $W\neq0$; el caso $W\equiv0$ solo se menciona en la observación ([[Lec16.pdf#page=10|L16, diap. 10]], [[Lec16.pdf#page=11|diap. 11]]).

## Esquema de la respuesta (qué decir, por orden)

1. El sistema, las soluciones, $W(t)$, la traza $\mathrm{Sp}\,\mathbb{P}$.
2. El enunciado del teorema 4.5.1.
3. Lema 4.5.1: $W'$ es una suma de $n$ determinantes.
4. El primer determinante: la fila $\dot\varphi_{1j}=\sum_kp_{1k}\varphi_{kj}$, restando filas ⇒ $p_{11}W$.
5. $W'=(\mathrm{Sp}\,\mathbb{P})W$ ⇒ la fórmula.
6. El caso particular de una EDLH-$n$: $\mathrm{Sp}\,\mathbb{P}=-p_1$.

## Qué más pueden preguntar

- El lema de la derivada de un determinante — Q62 ([[Lec16.pdf#page=6|L16, diap. 6]]).
- Observación: si las soluciones son linealmente dependientes, $W(t_0)=0\Leftrightarrow W\equiv0$ ([[Lec16.pdf#page=11|L16, diap. 11]]).

## Errores típicos

- El factor de la fila $n$-ésima es $(-p_{1n})$; en la pizarra hay un lapsus: $(-p_n)$ ⟦T-L16P09⟧ ([[Lec16.pdf#page=9|L16, diap. 9]]).
- La cabecera de las diapositivas del §5 dice «Cap. 3», aunque es el capítulo 4, sobre sistemas ⟦S-L16P04⟧ ([[Lec16.pdf#page=4|L16, diap. 4]]).

## Preguntas relacionadas

- [[Q62 Lema de la derivada de un determinante]] — Lema de la derivada de un determinante.
- [[Q58 Teorema de las propiedades de la matriz fundamental]] — Teorema de las propiedades de la matriz fundamental.
- [[Q42 Wronskiano]] — El determinante de Wronski.

## Tarjetas

#flashcards/ode

¿La fórmula de Ostrogradski–Liouville?::$W(t)=W(t_0)e^{\int_{t_0}^t\mathrm{Sp}\,\mathbb{P}(\tau)d\tau}$ ([[Lec16.pdf#page=11|L16, diap. 11]])
¿Fórmula de Liouville para una EDLH-$n$?::$\mathcal W(t)=\mathcal W(t_0)e^{-\int_{t_0}^tp_1dt}$, pues $\mathrm{Sp}\,\mathbb{P}=-p_1$ ([[Lec16.pdf#page=13|L16, diap. 13]], [[Lec16.pdf#page=14|diap. 14]])

## Fuentes

- [[Lec15.pdf#page=11|L15, diap. 11]] · [[Lec15-es#^s11|transcripción Lec15, diapositiva 11]]
- [[Lec16.pdf#page=4|L16, diap. 4]] · [[Lec16-es#^s4|transcripción Lec16, diapositiva 4]]
- [[Lec16.pdf#page=5|L16, diap. 5]] · [[Lec16-es#^s5|transcripción Lec16, diapositiva 5]]
- [[Lec16.pdf#page=6|L16, diap. 6]] · [[Lec16-es#^s6|transcripción Lec16, diapositiva 6]]
- [[Lec16.pdf#page=7|L16, diap. 7]] · [[Lec16-es#^s7|transcripción Lec16, diapositiva 7]]
- [[Lec16.pdf#page=8|L16, diap. 8]] · [[Lec16-es#^s8|transcripción Lec16, diapositiva 8]]
- [[Lec16.pdf#page=9|L16, diap. 9]] · [[Lec16-es#^s9|transcripción Lec16, diapositiva 9]]
- [[Lec16.pdf#page=10|L16, diap. 10]] · [[Lec16-es#^s10|transcripción Lec16, diapositiva 10]]
- [[Lec16.pdf#page=11|L16, diap. 11]] · [[Lec16-es#^s11|transcripción Lec16, diapositiva 11]]
- [[Lec16.pdf#page=12|L16, diap. 12]] · [[Lec16-es#^s12|transcripción Lec16, diapositiva 12]]
- [[Lec16.pdf#page=13|L16, diap. 13]] · [[Lec16-es#^s13|transcripción Lec16, diapositiva 13]]
- [[Lec16.pdf#page=14|L16, diap. 14]] · [[Lec16-es#^s14|transcripción Lec16, diapositiva 14]]

Notas: [[Traza de una matriz]], [[Determinante de soluciones de un sistema lineal homogéneo]], [[Fórmula de Ostrogradski–Liouville]]
