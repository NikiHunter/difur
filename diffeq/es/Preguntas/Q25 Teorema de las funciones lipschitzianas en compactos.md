---
type: exam-question
id: Q25
number: 25
original: "Теорема о липшицевых функциях на компактах."
topic: "[[Teorema de las funciones lipschitzianas en compactos]]"
tags: [exam, ode/lipschitz]
sources: ["[[Lec07.pdf#page=4]]", "[[Lec07-es#^s4]]", "[[Lec07.pdf#page=5]]", "[[Lec07-es#^s5]]", "[[Lec07.pdf#page=11]]", "[[Lec07-es#^s11]]", "[[Lec07.pdf#page=12]]", "[[Lec07-es#^s12]]", "[[Lec07.pdf#page=13]]", "[[Lec07-es#^s13]]", "[[Lec07.pdf#page=14]]", "[[Lec07-es#^s14]]", "[[Lec07.pdf#page=15]]", "[[Lec07-es#^s15]]", "[[Lec08.pdf#page=12]]", "[[Lec08-es#^s12]]"]
prereqs: ["[[Condición de Lipschitz]]", "[[Condición de Lipschitz local]]", "[[Teorema de las funciones lipschitzianas en compactos]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q25. Teorema de las funciones lipschitzianas en compactos.

> [!abstract] Respuesta en 30 segundos
> Teorema 2.3.2: si $f\in C(G)$ y $f\in\mathrm{Lip}_{x,loc}(G)$, entonces $f\in\mathrm{Lip}_x(K)$ en todo compacto $K\subset G$ ([[Lec07.pdf#page=11|L7, diap. 11]]). Por reducción al absurdo: existen pares $(t_m,\bar x_m)$, $(t_m,\bar{\bar x}_m)$ con $|f(t_m,\bar x_m)-f(t_m,\bar{\bar x}_m)|>L_m|\bar x_m-\bar{\bar x}_m|$, $L_m\to\infty$; extraemos subsucesiones convergentes; para $\bar x_0=\bar{\bar x}_0$ se llega a una contradicción con la lipschitzianidad local, y para $\bar x_0\neq\bar{\bar x}_0$, con la acotación de la $\mathcal F=\frac{|f(t,x)-f(t,y)|}{|x-y|}$ continua ([[Lec07.pdf#page=12|L7, diap. 12]], [[Lec07.pdf#page=14|diap. 14]], [[Lec07.pdf#page=15|diap. 15]]).

## Respuesta detallada

### Definiciones

![[Condición de Lipschitz#^def]]

![[Condición de Lipschitz local#^def]]

### Teorema

![[Teorema de las funciones lipschitzianas en compactos#^thm]]

### Demostración

![[Teorema de las funciones lipschitzianas en compactos#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 2.3.2.
2. La negación: sucesiones de pares y $L_m\to\infty$ $(*)$.
3. Elección de subsucesiones convergentes (índices comunes).
4. Caso 1: los límites coinciden: contradicción con $(**)$.
5. Caso 2: los límites son distintos: $\mathcal F$ está acotada en un entorno, contradicción con $(*)$.

## Qué más pueden preguntar

- Aplicación: estimaciones de las aproximaciones de Picard en el compacto $R$ ([[Lec08.pdf#page=12|L8, diap. 12]]).

## Errores típicos

- La continuidad de $f$ es necesaria: en ella se apoya la continuidad de $\mathcal F$ en el caso 2 ([[Lec07.pdf#page=14|L7, diap. 14]]).
- La subsucesión de la segunda sucesión se elige entre los índices $m_k$ ya seleccionados ([[Lec07.pdf#page=13|L7, diap. 13]]).

## Preguntas relacionadas

- [[Q23 Condición de Lipschitz y condición de Lipschitz local]] — La condición de Lipschitz. La condición de Lipschitz local.
- [[Q24 Criterio de lipschitzianidad local]] — Criterio de lipschitzianidad local para funciones.
- [[Q28 Lema de la estimación de las iteraciones de Picard]] — Lema de la estimación de las aproximaciones de Picard.

## Tarjetas

#flashcards/ode

¿Teorema 2.3.2 de las funciones lipschitzianas en compactos?::$f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$ ⇒ $f\in\mathrm{Lip}_x(K)$ en todo compacto $K\subset G$ ([[Lec07.pdf#page=11|L7, diap. 11]])

## Fuentes

- [[Lec07.pdf#page=4|L7, diap. 4]] · [[Lec07-es#^s4|transcripción Lec07, diapositiva 4]]
- [[Lec07.pdf#page=5|L7, diap. 5]] · [[Lec07-es#^s5|transcripción Lec07, diapositiva 5]]
- [[Lec07.pdf#page=11|L7, diap. 11]] · [[Lec07-es#^s11|transcripción Lec07, diapositiva 11]]
- [[Lec07.pdf#page=12|L7, diap. 12]] · [[Lec07-es#^s12|transcripción Lec07, diapositiva 12]]
- [[Lec07.pdf#page=13|L7, diap. 13]] · [[Lec07-es#^s13|transcripción Lec07, diapositiva 13]]
- [[Lec07.pdf#page=14|L7, diap. 14]] · [[Lec07-es#^s14|transcripción Lec07, diapositiva 14]]
- [[Lec07.pdf#page=15|L7, diap. 15]] · [[Lec07-es#^s15|transcripción Lec07, diapositiva 15]]
- [[Lec08.pdf#page=12|L8, diap. 12]] · [[Lec08-es#^s12|transcripción Lec08, diapositiva 12]]

Notas: [[Condición de Lipschitz]], [[Condición de Lipschitz local]], [[Teorema de las funciones lipschitzianas en compactos]]
