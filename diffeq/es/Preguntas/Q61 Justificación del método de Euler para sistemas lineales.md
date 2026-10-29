---
type: exam-question
id: Q61
number: 61
original: "Обоснование метода Эйлера для линейных систем."
topic: "[[Método de Euler para sistemas lineales]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec13.pdf#page=12]]", "[[Lec13-es#^s12]]", "[[Lec13.pdf#page=16]]", "[[Lec13-es#^s16]]", "[[Lec15.pdf#page=29]]", "[[Lec15-es#^s29]]", "[[Lec15.pdf#page=30]]", "[[Lec15-es#^s30]]", "[[Lec15.pdf#page=31]]", "[[Lec15-es#^s31]]", "[[Lec15.pdf#page=32]]", "[[Lec15-es#^s32]]", "[[Lec15.pdf#page=33]]", "[[Lec15-es#^s33]]", "[[Lec15.pdf#page=34]]", "[[Lec15-es#^s34]]", "[[Lec15.pdf#page=35]]", "[[Lec15-es#^s35]]", "[[Lec16.pdf#page=14]]", "[[Lec16-es#^s14]]", "[[Lec16.pdf#page=15]]", "[[Lec16-es#^s15]]", "[[Lec16.pdf#page=16]]", "[[Lec16-es#^s16]]"]
prereqs: ["[[Sistema lineal homogéneo con matriz constante]]", "[[Método de Euler para sistemas lineales]]", "[[Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)]]"]
status: draft
confidence: low
time_to_answer: "8 min"
---
# Q61. Justificación del método de Euler para sistemas lineales.

> [!abstract] Respuesta en 30 segundos
> Para $\frac{dx}{dt}=\mathbb{A}x$ con $\mathbb{A}$ constante buscamos soluciones $x=\gamma e^{\lambda t}$: es solución $\Leftrightarrow$ $\mathbb{A}\gamma=\lambda\gamma$, es decir, $\lambda$ es raíz de $\det(\mathbb{A}-\lambda\mathbb{E})=0$ y $\gamma$ es un vector propio ([[Lec15.pdf#page=29|L15, diap. 29]], [[Lec15.pdf#page=30|diap. 30]]). $\lambda_i$ reales simples: $\Phi=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})$ ([[Lec15.pdf#page=31|L15, diap. 31]]); un par complejo: $\mathrm{Re}$ y $\mathrm{Im}$ son soluciones $\gamma e^{\lambda t}$, $\Psi=\Phi C$ con $\det C=-\frac1{2i}\neq0$ ([[Lec15.pdf#page=32|L15, diap. 32]], [[Lec15.pdf#page=34|diap. 34]]); multiplicidad $k$: una solución de la forma $(\gamma_1(t),\dots,\gamma_n(t))^Te^{\lambda t}$ con polinomios de grado $\le k-1$ ([[Lec15.pdf#page=35|L15, diap. 35]]).

## Respuesta detallada

### Definiciones

![[Sistema lineal homogéneo con matriz constante#^def]]

### Demostración

![[Método de Euler para sistemas lineales#^proof]]

### Método

![[Método de Euler para sistemas lineales#^idea]]

![[Método de Euler para sistemas lineales#^algo]]

### Ejemplo

![[Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)#^example]]

> [!gap] Casos 1 y 3 sin demostración
> La independencia lineal de $\gamma_ie^{\lambda_it}$ (caso 1) y la afirmación sobre el rango $nk-k$ (caso 3) no se demuestran en las diapositivas ([[Lec15.pdf#page=31|L15, diap. 31]], [[Lec15.pdf#page=35|diap. 35]]).

## Esquema de la respuesta (qué decir, por orden)

1. Una matriz constante $\mathbb{A}$, soluciones $\gamma e^{\lambda t}$.
2. Valores propios: $\det(\mathbb{A}-\lambda\mathbb{E})=0$.
3. Caso 1: reales simples.
4. Caso 2: un par complejo, paso a la $\Psi=\Phi C$ real.
5. Caso 3: valores propios múltiples, polinomios de grado $\le k-1$.
6. Ejemplo $\lambda=3,-1$.

## Qué más pueden preguntar

- Ejemplo: $\lambda=3,-1$, $\Phi=\begin{pmatrix}e^{3t}&-e^{-t}\\ e^{3t}&e^{-t}\end{pmatrix}$ ([[Lec16.pdf#page=15|L16, diap. 15]]).
- El análogo para una EDLH-$n$: el método de Euler y el lema 3.3.4 ([[Lec13.pdf#page=16|L13, diap. 16]], [[Lec13.pdf#page=12|diap. 12]]).

## Errores típicos

- Para $\lambda$ complejo el vector propio $\gamma$ es complejo (la diapositiva pone $\gamma\in\mathbb{R}^n$) ⟦M-L15P29⟧ ([[Lec15.pdf#page=29|L15, diap. 29]]).
- Las notaciones del caso de valores propios múltiples en la diapositiva no concuerdan ⟦A-L15P35⟧ ([[Lec15.pdf#page=35|L15, diap. 35]]).

## Preguntas relacionadas

- [[Q49 Justificación del método de Euler]] — Justificación del método de Euler.
- [[Q57 Forma general de una matriz fundamental]] — Forma general de una matriz fundamental.
- [[Q60 Justificación del método de Lagrange para sistemas lineales]] — Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).
- [[Q48 Sistema fundamental real]] — Paso a un SFS real.

## Tarjetas

#flashcards/ode

¿Cuándo es $\gamma e^{\lambda t}$ solución del sistema $x'=\mathbb{A}x$?::Cuando $\mathbb{A}\gamma=\lambda\gamma$: $\lambda$ es un valor propio y $\gamma\neq0$ es un vector propio ([[Lec15.pdf#page=29|L15, diap. 29]])
¿Matriz fundamental con valores propios reales simples?::$\Phi(t)=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})$ ([[Lec15.pdf#page=31|L15, diap. 31]])

## Fuentes

- [[Lec13.pdf#page=12|L13, diap. 12]] · [[Lec13-es#^s12|transcripción Lec13, diapositiva 12]]
- [[Lec13.pdf#page=16|L13, diap. 16]] · [[Lec13-es#^s16|transcripción Lec13, diapositiva 16]]
- [[Lec15.pdf#page=29|L15, diap. 29]] · [[Lec15-es#^s29|transcripción Lec15, diapositiva 29]]
- [[Lec15.pdf#page=30|L15, diap. 30]] · [[Lec15-es#^s30|transcripción Lec15, diapositiva 30]]
- [[Lec15.pdf#page=31|L15, diap. 31]] · [[Lec15-es#^s31|transcripción Lec15, diapositiva 31]]
- [[Lec15.pdf#page=32|L15, diap. 32]] · [[Lec15-es#^s32|transcripción Lec15, diapositiva 32]]
- [[Lec15.pdf#page=33|L15, diap. 33]] · [[Lec15-es#^s33|transcripción Lec15, diapositiva 33]]
- [[Lec15.pdf#page=34|L15, diap. 34]] · [[Lec15-es#^s34|transcripción Lec15, diapositiva 34]]
- [[Lec15.pdf#page=35|L15, diap. 35]] · [[Lec15-es#^s35|transcripción Lec15, diapositiva 35]]
- [[Lec16.pdf#page=14|L16, diap. 14]] · [[Lec16-es#^s14|transcripción Lec16, diapositiva 14]]
- [[Lec16.pdf#page=15|L16, diap. 15]] · [[Lec16-es#^s15|transcripción Lec16, diapositiva 15]]
- [[Lec16.pdf#page=16|L16, diap. 16]] · [[Lec16-es#^s16|transcripción Lec16, diapositiva 16]]

Notas: [[Sistema lineal homogéneo con matriz constante]], [[Método de Euler para sistemas lineales]], [[Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)]]
