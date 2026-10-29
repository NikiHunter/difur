---
type: exam-question
id: Q11
number: 11
original: "Интегрирующий множитель. Теорема о существовании интегрирующего множителя."
topic: "[[Factor integrante]]"
tags: [exam, ode/first-order-methods]
sources: ["[[Lec03.pdf#page=14]]", "[[Lec03-es#^s14]]", "[[Lec03.pdf#page=15]]", "[[Lec03-es#^s15]]", "[[Lec03.pdf#page=16]]", "[[Lec03-es#^s16]]", "[[Lec03.pdf#page=17]]", "[[Lec03-es#^s17]]", "[[Lec03.pdf#page=18]]", "[[Lec03-es#^s18]]", "[[Lec03.pdf#page=19]]", "[[Lec03-es#^s19]]", "[[Lec03.pdf#page=20]]", "[[Lec03-es#^s20]]"]
prereqs: ["[[Factor integrante]]", "[[Teorema de existencia de un factor integrante]]", "[[Método del factor integrante]]"]
status: draft
confidence: high
time_to_answer: "10 min"
---
# Q11. Factor integrante. Teorema de existencia de un factor integrante.

> [!abstract] Respuesta en 30 segundos
> $\mu(x,y)$ es un factor integrante si $\mu\in C^1(G)$, $\mu\neq0$ y $\mu m\,dx+\mu n\,dy=0$ es una ecuación exacta ([[Lec03.pdf#page=15|L3, diap. 15]]). Teorema 1.3.4: para $w\in C^1(G)$ existe un factor de la forma $\mu(w(x,y))$ $\Leftrightarrow$ $\frac{m w_y-n w_x}{n_x-m_y}$ depende solo de $w$ ([[Lec03.pdf#page=16|L3, diap. 16]]); entonces $\mu=e^{\int f(w)dw}$, $f=\frac{n_x-m_y}{m w_y-n w_x}$ ⟦M-L03P18⟧; para $w=x$ y $w=y$ se obtienen $\mu(x)$ y $\mu(y)$ ([[Lec03.pdf#page=20|L3, diap. 20]]).

## Respuesta detallada

### Definiciones

![[Factor integrante#^def]]

### Teorema

![[Teorema de existencia de un factor integrante#^thm]]

### Demostración

![[Teorema de existencia de un factor integrante#^proof]]

### Método

![[Método del factor integrante#^algo]]

## Esquema de la respuesta (qué decir, por orden)

1. Definición 1.3.2.
2. Teorema 1.3.4 (⇔).
3. (N): la condición $\partial(\mu m)/\partial y=\partial(\mu n)/\partial x$ y la regla de la cadena ⇒ $\frac1\mu\frac{d\mu}{dw}$ es función de $w$.
4. (S): $\mu=e^{\int f dw}$, comprobación de las tres propiedades.
5. Casos particulares $\mu(x)$, $\mu(y)$.

## Qué más pueden preguntar

- Por qué $\mu(w)\in C^1(G)$ y $\mu\neq0$ ([[Lec03.pdf#page=19|L3, diap. 19]]).
- Tras multiplicar por $\mu$: las fórmulas de las ecuaciones exactas, Q10 ([[Lec03.pdf#page=14|L3, diap. 14]]).

## Errores típicos

- En la suficiencia la pizarra define $f(w)$ con una fracción «invertida» ⟦M-L03P18⟧: hay que tomar $f=\frac{n_x-m_y}{m w_y-n w_x}$ ([[Lec03.pdf#page=18|L3, diap. 18]]).
- En el caso $w=x$ el denominador es $-n$, y en el caso $w=y$ es $m$ ([[Lec03.pdf#page=20|L3, diap. 20]]).

## Preguntas relacionadas

- [[Q10 Ecuaciones exactas]] — Ecuaciones exactas.
- [[Q07 Integral e integral suave]] — Los conceptos de integral e integral suave para una ecuación en forma simétrica.

## Tarjetas

#flashcards/ode

¿Definición de factor integrante?::$\mu\in C^1(G)$, $\mu\neq0$ y $\mu m\,dx+\mu n\,dy=0$ es una ecuación exacta ([[Lec03.pdf#page=15|L3, diap. 15]])
¿Cuándo existe un factor integrante $\mu(x)$?::Cuando $\frac{n_x-m_y}{-n}=f(x)$ depende solo de $x$; entonces $\mu=e^{\int f(x)dx}$ ([[Lec03.pdf#page=20|L3, diap. 20]])

## Fuentes

- [[Lec03.pdf#page=14|L3, diap. 14]] · [[Lec03-es#^s14|transcripción Lec03, diapositiva 14]]
- [[Lec03.pdf#page=15|L3, diap. 15]] · [[Lec03-es#^s15|transcripción Lec03, diapositiva 15]]
- [[Lec03.pdf#page=16|L3, diap. 16]] · [[Lec03-es#^s16|transcripción Lec03, diapositiva 16]]
- [[Lec03.pdf#page=17|L3, diap. 17]] · [[Lec03-es#^s17|transcripción Lec03, diapositiva 17]]
- [[Lec03.pdf#page=18|L3, diap. 18]] · [[Lec03-es#^s18|transcripción Lec03, diapositiva 18]]
- [[Lec03.pdf#page=19|L3, diap. 19]] · [[Lec03-es#^s19|transcripción Lec03, diapositiva 19]]
- [[Lec03.pdf#page=20|L3, diap. 20]] · [[Lec03-es#^s20|transcripción Lec03, diapositiva 20]]

Notas: [[Factor integrante]], [[Teorema de existencia de un factor integrante]], [[Método del factor integrante]]
