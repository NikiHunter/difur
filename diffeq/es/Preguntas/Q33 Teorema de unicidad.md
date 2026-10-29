---
type: exam-question
id: Q33
number: 33
original: "Теорема единственности."
topic: "[[Teorema de unicidad]]"
tags: [exam, ode/uniqueness]
sources: ["[[Lec09.pdf#page=11]]", "[[Lec09-es#^s11]]", "[[Lec09.pdf#page=14]]", "[[Lec09-es#^s14]]", "[[Lec10.pdf#page=4]]", "[[Lec10-es#^s4]]", "[[Lec10.pdf#page=5]]", "[[Lec10-es#^s5]]", "[[Lec10.pdf#page=6]]", "[[Lec10-es#^s6]]", "[[Lec10.pdf#page=7]]", "[[Lec10-es#^s7]]", "[[Lec10.pdf#page=8]]", "[[Lec10-es#^s8]]"]
prereqs: ["[[Dominio de unicidad]]", "[[Teorema de unicidad]]"]
status: draft
confidence: medium
time_to_answer: "6 min"
---
# Q33. Teorema de unicidad.

> [!abstract] Respuesta en 30 segundos
> Teorema 2.5.1: si $f\in C(G)$ y $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$, entonces $G$ es un dominio de unicidad ([[Lec10.pdf#page=4|L10, diap. 4]]). Dos soluciones con datos iniciales $(t_0,x_0)$ en $(\alpha,\beta)=(a_1,b_1)\cap(a_2,b_2)$ se escriben mediante la ecuación integral; en un entorno $U(t_0,x_0)$ con constante de Lipschitz $L$, para $v=|\varphi_1-\varphi_2|$ obtenemos $0\le v(t)\le|\int_{t_0}^tLv(s)ds|$ ([[Lec10.pdf#page=5|L10, diap. 5]], [[Lec10.pdf#page=6|diap. 6]]), y por el corolario del lema de Gronwall $v\equiv0$ ([[Lec10.pdf#page=7|L10, diap. 7]]).

## Respuesta detallada

### Definiciones

![[Dominio de unicidad#^def]]

### Teorema

![[Teorema de unicidad#^thm]]

### Demostración

![[Teorema de unicidad#^proof]]

> [!gap] Las gráficas de las soluciones en el entorno $U$
> En la pizarra se supone que $(t,\varphi_i(t))\in U(t_0,x_0)$ en todo $(a_i,b_i)$; no se discute cómo reducir los intervalos si fuera necesario ([[Lec10.pdf#page=5|L10, diap. 5]]).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 2.5.1.
2. Dos soluciones, las ecuaciones integrales, el entorno $U$ con constante $L$.
3. La función $v=|\varphi_1-\varphi_2|$ en la intersección de los intervalos.
4. La estimación $0\le v\le|\int Lv|$.
5. El corolario del lema de Gronwall ⇒ $v\equiv0$.

## Qué más pueden preguntar

- El corolario del lema de Gronwall ([[Lec09.pdf#page=14|L9, diap. 14]]).
- El teorema de existencia y unicidad 2.5.2, Q34 ([[Lec10.pdf#page=8|L10, diap. 8]]).

## Errores típicos

- En la pizarra faltan índices ($\varphi(s)$ en lugar de $\varphi_2(s)$) ⟦T-L10P05⟧ ([[Lec10.pdf#page=5|L10, diap. 5]]).
- Hace falta precisamente la estimación con el valor absoluto de una integral: es la forma del corolario del lema de Gronwall ([[Lec10.pdf#page=6|L10, diap. 6]]).

## Preguntas relacionadas

- [[Q32 Lema de Gronwall]] — Lema de Gronwall.
- [[Q31 Punto de unicidad y dominio de unicidad]] — Punto de unicidad y dominio de unicidad.
- [[Q34 Teorema de existencia y unicidad]] — Teorema de existencia y unicidad.
- [[Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares]] — Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.

## Tarjetas

#flashcards/ode

¿Teorema de unicidad 2.5.1?::$f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$ ⇒ $G$ es un dominio de unicidad ([[Lec10.pdf#page=4|L10, diap. 4]])
¿Estimación clave en la demostración del teorema 2.5.1?::$0\le v(t)\le|\int_{t_0}^tLv(s)ds|$, $v=|\varphi_1-\varphi_2|$ ⇒ $v\equiv0$ por Gronwall ([[Lec10.pdf#page=6|L10, diap. 6]])

## Fuentes

- [[Lec09.pdf#page=11|L9, diap. 11]] · [[Lec09-es#^s11|transcripción Lec09, diapositiva 11]]
- [[Lec09.pdf#page=14|L9, diap. 14]] · [[Lec09-es#^s14|transcripción Lec09, diapositiva 14]]
- [[Lec10.pdf#page=4|L10, diap. 4]] · [[Lec10-es#^s4|transcripción Lec10, diapositiva 4]]
- [[Lec10.pdf#page=5|L10, diap. 5]] · [[Lec10-es#^s5|transcripción Lec10, diapositiva 5]]
- [[Lec10.pdf#page=6|L10, diap. 6]] · [[Lec10-es#^s6|transcripción Lec10, diapositiva 6]]
- [[Lec10.pdf#page=7|L10, diap. 7]] · [[Lec10-es#^s7|transcripción Lec10, diapositiva 7]]
- [[Lec10.pdf#page=8|L10, diap. 8]] · [[Lec10-es#^s8|transcripción Lec10, diapositiva 8]]

Notas: [[Dominio de unicidad]], [[Teorema de unicidad]]
