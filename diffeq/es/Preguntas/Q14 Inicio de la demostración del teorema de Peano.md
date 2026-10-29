---
type: exam-question
id: Q14
number: 14
original: "Начало доказательства теоремы Пеано."
topic: "[[Teorema de Peano]]"
tags: [exam, ode/peano]
sources: ["[[Lec04.pdf#page=7]]", "[[Lec04-es#^s7]]", "[[Lec05.pdf#page=4]]", "[[Lec05-es#^s4]]", "[[Lec05.pdf#page=5]]", "[[Lec05-es#^s5]]", "[[Lec05.pdf#page=6]]", "[[Lec05-es#^s6]]", "[[Lec05.pdf#page=7]]", "[[Lec05-es#^s7]]", "[[Lec05.pdf#page=8]]", "[[Lec05-es#^s8]]"]
prereqs: ["[[Poligonal de Euler]]", "[[Teorema de Peano]]"]
status: draft
confidence: medium
time_to_answer: "6 min"
---
# Q14. Comienzo de la demostración del teorema de Peano.

> [!abstract] Respuesta en 30 segundos
> Basta demostrar que la ecuación integral tiene solución (lema 1.4.1). Construimos en $G$ un rectángulo $R=\{|t-t_0|\le a,\ |x-x_0|\le b\}\subset G$, que es compacto ([[Lec05.pdf#page=5|L5, diap. 5]]); $M:=\max_R|f|$, $h:=\min\{a,\frac bM\}$; demostramos la existencia en $[t_0,t_0+h]$; sobre la partición $t_0<t_1<\dots<t_k=t_0+h$ construimos la poligonal de Euler ([[Lec05.pdf#page=6|L5, diap. 6]], [[Lec05.pdf#page=7|diap. 7]]).

## Respuesta detallada

### Definiciones

![[Poligonal de Euler#^def]]

### Teorema

![[Teorema de Peano#^thm2]]

### Demostración

![[Teorema de Peano#^proof-start]]

> [!gap] Solo el segmento $[t_0,t_0+h]$
> La solución se construye en $[t_0,t_0+h]$ («Demostremos que la solución de la ecuación integral existe en $[t_0,t_0+h]$»); las diapositivas no tratan el segmento $[t_0-h,t_0]$ ([[Lec05.pdf#page=6|L5, diap. 6]]).

## Esquema de la respuesta (qué decir, por orden)

1. Reducción a la ecuación integral.
2. El rectángulo $R\subset G$ y su compacidad.
3. $M=\max_R|f|$ (se alcanza en un compacto), $h=\min\{a,b/M\}$.
4. La partición $[t_0,t_0+h]$ y la fórmula de la poligonal de Euler.

## Qué más pueden preguntar

- Por qué $R$ puede construirse: $G$ es un dominio ([[Lec05.pdf#page=5|L5, diap. 5]]).
- Las propiedades de la poligonal: lema 1.4.2, Q15 ([[Lec05.pdf#page=8|L5, diap. 8]]).

## Errores típicos

- En la diapositiva impresa $h=\min\{a,\frac bm\}$ es una errata; lo correcto es $\frac bM$ ⟦S-L05P08⟧ ([[Lec05.pdf#page=8|L5, diap. 8]]).
- La $g'(t)$ de la poligonal es discontinua en los nodos; los valores $g'(t_0)$, $g'(t_k)$ se fijan por convenio ([[Lec05.pdf#page=7|L5, diap. 7]]).

## Preguntas relacionadas

- [[Q13 Teorema de Peano y lema de la ecuación integral equivalente]] — Teorema de Peano. Lema de la ecuación integral equivalente.
- [[Q15 Poligonales de Euler y el lema de sus propiedades]] — Poligonales de Euler. Lema sobre las propiedades de las poligonales de Euler.
- [[Q19 Conclusión de la demostración del teorema de Peano]] — Final de la demostración del teorema de Peano.

## Tarjetas

#flashcards/ode

¿Cómo empieza la demostración del teorema de Peano?::Reducimos a la ecuación integral y construimos el compacto $R\subset G$, $M=\max_R|f|$, $h=\min\{a,b/M\}$ ([[Lec05.pdf#page=6|L5, diap. 6]])
¿Fórmula de la poligonal de Euler en $[t_m,t_{m+1}]$?::$g(t)=g(t_m)+f(t_m,g(t_m))(t-t_m)$ ([[Lec05.pdf#page=7|L5, diap. 7]])

## Fuentes

- [[Lec04.pdf#page=7|L4, diap. 7]] · [[Lec04-es#^s7|transcripción Lec04, diapositiva 7]]
- [[Lec05.pdf#page=4|L5, diap. 4]] · [[Lec05-es#^s4|transcripción Lec05, diapositiva 4]]
- [[Lec05.pdf#page=5|L5, diap. 5]] · [[Lec05-es#^s5|transcripción Lec05, diapositiva 5]]
- [[Lec05.pdf#page=6|L5, diap. 6]] · [[Lec05-es#^s6|transcripción Lec05, diapositiva 6]]
- [[Lec05.pdf#page=7|L5, diap. 7]] · [[Lec05-es#^s7|transcripción Lec05, diapositiva 7]]
- [[Lec05.pdf#page=8|L5, diap. 8]] · [[Lec05-es#^s8|transcripción Lec05, diapositiva 8]]

Notas: [[Poligonal de Euler]], [[Teorema de Peano]]
