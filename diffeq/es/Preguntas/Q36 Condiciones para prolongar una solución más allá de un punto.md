---
type: exam-question
id: Q36
number: 36
original: "Необходимые и достаточные условия продолжимости решения за точку."
topic: "[[Condiciones necesarias y suficientes para prolongar una solución]]"
tags: [exam, ode/extension]
sources: ["[[Lec10.pdf#page=9]]", "[[Lec10-es#^s9]]", "[[Lec10.pdf#page=10]]", "[[Lec10-es#^s10]]", "[[Lec10.pdf#page=11]]", "[[Lec10-es#^s11]]", "[[Lec10.pdf#page=12]]", "[[Lec10-es#^s12]]", "[[Lec10.pdf#page=13]]", "[[Lec10-es#^s13]]", "[[Lec10.pdf#page=14]]", "[[Lec10-es#^s14]]"]
prereqs: ["[[Prolongación de una solución]]", "[[Condiciones necesarias y suficientes para prolongar una solución]]"]
status: draft
confidence: medium
time_to_answer: "8 min"
---
# Q36. Condiciones necesarias y suficientes para prolongar una solución más allá de un punto.

> [!abstract] Respuesta en 30 segundos
> Teorema 2.6.1: una solución $\varphi$ en $(a,b)$ es prolongable a la derecha más allá de $b$ $\Leftrightarrow$ existe $\lim_{t\to b-0}\varphi(t)=\beta$ y $(b,\beta)\in G$ ([[Lec10.pdf#page=10|L10, diap. 10]]). (N): la prolongación $\psi$ es continua en el punto interior $b$, $\beta=\psi(b)$ ([[Lec10.pdf#page=11|L10, diap. 11]]). (S): por el teorema de Picard resolvemos el problema de Cauchy con datos iniciales $(b,\beta)$, pegamos $\psi=\varphi$ en $(a,b)$ y $\psi=\varphi_1$ en $[b,b_2)$, y comprobamos la ecuación integral ([[Lec10.pdf#page=12|L10, diap. 12]], [[Lec10.pdf#page=13|diap. 13]]).

## Respuesta detallada

### Definiciones

![[Prolongación de una solución#^def]]

### Teorema

![[Condiciones necesarias y suficientes para prolongar una solución#^thm]]

### Demostración

![[Condiciones necesarias y suficientes para prolongar una solución#^proof]]

### Ejemplo

![[Condiciones necesarias y suficientes para prolongar una solución#^remark]]

> [!gap] El intervalo de $\varphi_1$ en el pegado
> En la pizarra el intervalo de la solución $\varphi_1$ y el dominio de continuidad de $f$ están escritos de forma imprecisa ⟦A-L10P12⟧; el paso al límite cuando $t\to b$ se da sin explicación ([[Lec10.pdf#page=12|L10, diap. 12]], [[Lec10.pdf#page=13|diap. 13]]).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 2.6.1.
2. (N): el límite en el punto $b$ mediante la continuidad de la prolongación.
3. (S): la solución del problema de Cauchy con datos iniciales $(b,\beta)$ por Picard.
4. Pegado $\psi$ y comprobación de la ecuación integral a la izquierda y a la derecha de $b$.
5. Observación: cuándo no es posible prolongar.

## Qué más pueden preguntar

- Observación: una solución no puede prolongarse si $(b,\varphi(b))$ está en la frontera de $G$ o si no hay límite ([[Lec10.pdf#page=14|L10, diap. 14]]).
- La definición de prolongación ([[Lec10.pdf#page=9|L10, diap. 9]]).

## Errores típicos

- Lapsus e imprecisiones en las pizarras: $(b,b_1)$ en lugar de $(b,b_2)$ ⟦T-L10P13⟧, los intervalos ⟦A-L10P11⟧ ([[Lec10.pdf#page=13|L10, diap. 13]], [[Lec10.pdf#page=11|diap. 11]]).
- Hacen falta las dos condiciones: la existencia del límite y $(b,\beta)\in G$ ([[Lec10.pdf#page=10|L10, diap. 10]]).

## Preguntas relacionadas

- [[Q35 Prolongación de soluciones]] — Prolongación de soluciones.
- [[Q37 Teorema de existencia de una solución completa]] — Teorema de existencia de una solución completa.
- [[Q26 Teorema de Picard e inicio de su demostración]] — Teorema de Picard y comienzo de su demostración.

## Tarjetas

#flashcards/ode

¿Criterio de prolongación de una solución a la derecha más allá de $b$ (teorema 2.6.1)?::$\exists\lim_{t\to b-0}\varphi(t)=\beta$ y $(b,\beta)\in G$ ([[Lec10.pdf#page=10|L10, diap. 10]])

## Fuentes

- [[Lec10.pdf#page=9|L10, diap. 9]] · [[Lec10-es#^s9|transcripción Lec10, diapositiva 9]]
- [[Lec10.pdf#page=10|L10, diap. 10]] · [[Lec10-es#^s10|transcripción Lec10, diapositiva 10]]
- [[Lec10.pdf#page=11|L10, diap. 11]] · [[Lec10-es#^s11|transcripción Lec10, diapositiva 11]]
- [[Lec10.pdf#page=12|L10, diap. 12]] · [[Lec10-es#^s12|transcripción Lec10, diapositiva 12]]
- [[Lec10.pdf#page=13|L10, diap. 13]] · [[Lec10-es#^s13|transcripción Lec10, diapositiva 13]]
- [[Lec10.pdf#page=14|L10, diap. 14]] · [[Lec10-es#^s14|transcripción Lec10, diapositiva 14]]

Notas: [[Prolongación de una solución]], [[Condiciones necesarias y suficientes para prolongar una solución]]
