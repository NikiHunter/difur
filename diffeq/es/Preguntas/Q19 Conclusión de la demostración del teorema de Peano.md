---
type: exam-question
id: Q19
number: 19
original: "Завершение доказательства теоремы Пеано."
topic: "[[Teorema de Peano]]"
tags: [exam, ode/peano]
sources: ["[[Lec04.pdf#page=7]]", "[[Lec04-es#^s7]]", "[[Lec04.pdf#page=9]]", "[[Lec04-es#^s9]]", "[[Lec05.pdf#page=4]]", "[[Lec05-es#^s4]]", "[[Lec05.pdf#page=6]]", "[[Lec05-es#^s6]]", "[[Lec05.pdf#page=8]]", "[[Lec05-es#^s8]]", "[[Lec05.pdf#page=11]]", "[[Lec05-es#^s11]]", "[[Lec05.pdf#page=15]]", "[[Lec05-es#^s15]]", "[[Lec05.pdf#page=17]]", "[[Lec05-es#^s17]]", "[[Lec05.pdf#page=18]]", "[[Lec05-es#^s18]]"]
prereqs: ["[[Teorema de Peano]]"]
status: draft
confidence: medium
time_to_answer: "8 min"
---
# Q19. Final de la demostración del teorema de Peano.

> [!abstract] Respuesta en 30 segundos
> Las poligonales $g_n$ con $|g_n'-f|<\frac1n$ son uniformemente acotadas y equicontinuas, así que por el lema de Arzelà–Ascoli $g_{n_p}\rightrightarrows\varphi$ en $[t_0,t_0+h]$ ([[Lec05.pdf#page=15|L5, diap. 15]]). El límite es continuo y $(t,\varphi(t))\in R\subset G$ ([[Lec05.pdf#page=17|L5, diap. 17]]); la cantidad $|\varphi(t)-x_0-\int_{t_0}^tf(s,\varphi(s))ds|$ se acota por una suma de tres términos que tienden a 0, luego $\varphi$ resuelve la ecuación integral ([[Lec05.pdf#page=18|L5, diap. 18]]).

## Respuesta detallada

### Teorema

![[Teorema de Peano#^thm2]]

### Demostración

![[Teorema de Peano#^proof-middle]]

![[Teorema de Peano#^proof-end]]

> [!gap] Justificación de los tres límites
> En la pizarra, que cada uno de los tres términos tiende a cero solo se indica con flechas «→0» ([[Lec05.pdf#page=18|L5, diap. 18]]).

> [!gap] El segmento $[t_0-h,t_0]$
> La existencia se demuestra en $[t_0,t_0+h]$; la otra mitad y el paso a un intervalo que contenga $t_0$ no se tratan ([[Lec05.pdf#page=6|L5, diap. 6]]).

## Esquema de la respuesta (qué decir, por orden)

1. Poligonales $g_n$, lema 1.4.5, lema de Arzelà–Ascoli ⇒ $g_n\rightrightarrows\varphi$.
2. 1) $\varphi$ es continua.
3. 2) $(t,\varphi(t))\in R\subset G$: $R$ es cerrado.
4. 3) Una estimación mediante $\pm g_n(t)$ y $\pm\int f(s,g_n(s))ds$: tres términos.
5. Conclusión: $\varphi$ es solución de la ecuación integral ⇒ solución del problema de Cauchy (lema 1.4.1).

## Qué más pueden preguntar

- Por qué el término central es pequeño: $|g_n'-f|<\frac1n$ por el lema 1.4.3 ([[Lec05.pdf#page=11|L5, diap. 11]]).
- Por qué basta resolver la ecuación integral: lema 1.4.1 ([[Lec04.pdf#page=9|L4, diap. 9]]).

## Errores típicos

- «De la continuidad uniforme se sigue la puntual» es un lapsus: se trata de la convergencia ⟦T-L05P17⟧ ([[Lec05.pdf#page=17|L5, diap. 17]]).
- En el término central el integrando lleva $g_n'(s)$, no $g_n'(t)$ ⟦T-L05P18⟧ ([[Lec05.pdf#page=18|L5, diap. 18]]).

## Preguntas relacionadas

- [[Q14 Inicio de la demostración del teorema de Peano]] — Comienzo de la demostración del teorema de Peano.
- [[Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli]] — Acotación uniforme y equicontinuidad. Lema de Arzelà–Ascoli.
- [[Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler]] — Acotación uniforme y equicontinuidad de las poligonales de Euler.
- [[Q13 Teorema de Peano y lema de la ecuación integral equivalente]] — Teorema de Peano. Lema de la ecuación integral equivalente.

## Tarjetas

#flashcards/ode

¿En qué tres términos se descompone la estimación al final de la demostración de Peano?::$|\varphi-g_n|+|\int(g_n'(s)-f(s,g_n(s)))ds|+|\int[f(s,g_n(s))-f(s,\varphi(s))]ds|$, todos $\to0$ ([[Lec05.pdf#page=18|L5, diap. 18]])

## Fuentes

- [[Lec04.pdf#page=7|L4, diap. 7]] · [[Lec04-es#^s7|transcripción Lec04, diapositiva 7]]
- [[Lec04.pdf#page=9|L4, diap. 9]] · [[Lec04-es#^s9|transcripción Lec04, diapositiva 9]]
- [[Lec05.pdf#page=4|L5, diap. 4]] · [[Lec05-es#^s4|transcripción Lec05, diapositiva 4]]
- [[Lec05.pdf#page=6|L5, diap. 6]] · [[Lec05-es#^s6|transcripción Lec05, diapositiva 6]]
- [[Lec05.pdf#page=8|L5, diap. 8]] · [[Lec05-es#^s8|transcripción Lec05, diapositiva 8]]
- [[Lec05.pdf#page=11|L5, diap. 11]] · [[Lec05-es#^s11|transcripción Lec05, diapositiva 11]]
- [[Lec05.pdf#page=15|L5, diap. 15]] · [[Lec05-es#^s15|transcripción Lec05, diapositiva 15]]
- [[Lec05.pdf#page=17|L5, diap. 17]] · [[Lec05-es#^s17|transcripción Lec05, diapositiva 17]]
- [[Lec05.pdf#page=18|L5, diap. 18]] · [[Lec05-es#^s18|transcripción Lec05, diapositiva 18]]

Notas: [[Teorema de Peano]]
