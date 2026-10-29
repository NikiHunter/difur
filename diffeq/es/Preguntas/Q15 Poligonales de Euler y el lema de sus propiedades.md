---
type: exam-question
id: Q15
number: 15
original: "Ломаные Эйлера. Лемма о свойствах ломаных Эйлера."
topic: "[[Poligonal de Euler]]"
tags: [exam, ode/peano]
sources: ["[[Lec05.pdf#page=7]]", "[[Lec05-es#^s7]]", "[[Lec05.pdf#page=8]]", "[[Lec05-es#^s8]]", "[[Lec05.pdf#page=9]]", "[[Lec05-es#^s9]]", "[[Lec05.pdf#page=10]]", "[[Lec05-es#^s10]]", "[[Lec05.pdf#page=11]]", "[[Lec05-es#^s11]]", "[[Lec05.pdf#page=16]]", "[[Lec05-es#^s16]]"]
prereqs: ["[[Poligonal de Euler]]", "[[Lema de las propiedades de las poligonales de Euler]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q15. Poligonales de Euler. Lema sobre las propiedades de las poligonales de Euler.

> [!abstract] Respuesta en 30 segundos
> La poligonal de Euler sobre la partición $t_0<t_1<\dots<t_k=t_0+h$: $g(t)=g(t_m)+f(t_m,g(t_m))(t-t_m)$ en $[t_m,t_{m+1}]$, $g(t_0)=x_0$; $g'$ es constante a trozos y discontinua en los nodos ([[Lec05.pdf#page=7|L5, diap. 7]]). Lema 1.4.2: $g$ está definida en $[t_0,t_0+h]$, $(t,g(t))\in R$ y $g(t)=x_0+\int_{t_0}^tg'(s)ds$; la demostración es por inducción sobre $m$ con la estimación $|g(t)-x_0|\le Mh\le b$ ([[Lec05.pdf#page=8|L5, diap. 8]], [[Lec05.pdf#page=9|diap. 9]], [[Lec05.pdf#page=10|diap. 10]]).

## Respuesta detallada

### Definiciones

![[Poligonal de Euler#^def]]

### Teorema

![[Lema de las propiedades de las poligonales de Euler#^thm]]

### Demostración

![[Lema de las propiedades de las poligonales de Euler#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. Notación: $R$, $M$, $h$.
2. La fórmula de la poligonal y el convenio sobre $g'$ en los nodos.
3. Lema 1.4.2: tres propiedades.
4. Base de la inducción ($m=1$): las tres propiedades en $[t_0,t_1]$.
5. Paso: $g'$ toma los valores $f$ en puntos de $R$ ⇒ $|g-x_0|\le Mh\le b$.

## Qué más pueden preguntar

- Dónde hace falta el punto 3: equicontinuidad de las poligonales, lema 1.4.5 ([[Lec05.pdf#page=16|L5, diap. 16]]).
- El lema 1.4.3 de la desigualdad para poligonales — Q16 ([[Lec05.pdf#page=11|L5, diap. 11]]).

## Errores típicos

- La errata $h=\min\{a,\frac bm\}$ en la diapositiva ⟦S-L05P08⟧: la estimación $M\cdot h\le M\cdot\frac bM=b$ necesita precisamente $M$ ([[Lec05.pdf#page=9|L5, diap. 9]]).
- La clave del punto 2: los valores de $g'$ son $f$ en los puntos $(t_m,g(t_m))\in R$, así que $|g'|\le M$ ([[Lec05.pdf#page=10|L5, diap. 10]]).

## Preguntas relacionadas

- [[Q14 Inicio de la demostración del teorema de Peano]] — Comienzo de la demostración del teorema de Peano.
- [[Q16 Lema de la desigualdad para poligonales de Euler]] — Lema de la desigualdad para las poligonales de Euler.
- [[Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler]] — Acotación uniforme y equicontinuidad de las poligonales de Euler.

## Tarjetas

#flashcards/ode

¿Propiedades de la poligonal de Euler (lema 1.4.2)?::$g$ está definida en $[t_0,t_0+h]$, $(t,g(t))\in R$, $g(t)=x_0+\int_{t_0}^tg'(s)ds$ ([[Lec05.pdf#page=8|L5, diap. 8]])

## Fuentes

- [[Lec05.pdf#page=7|L5, diap. 7]] · [[Lec05-es#^s7|transcripción Lec05, diapositiva 7]]
- [[Lec05.pdf#page=8|L5, diap. 8]] · [[Lec05-es#^s8|transcripción Lec05, diapositiva 8]]
- [[Lec05.pdf#page=9|L5, diap. 9]] · [[Lec05-es#^s9|transcripción Lec05, diapositiva 9]]
- [[Lec05.pdf#page=10|L5, diap. 10]] · [[Lec05-es#^s10|transcripción Lec05, diapositiva 10]]
- [[Lec05.pdf#page=11|L5, diap. 11]] · [[Lec05-es#^s11|transcripción Lec05, diapositiva 11]]
- [[Lec05.pdf#page=16|L5, diap. 16]] · [[Lec05-es#^s16|transcripción Lec05, diapositiva 16]]

Notas: [[Poligonal de Euler]], [[Lema de las propiedades de las poligonales de Euler]]
