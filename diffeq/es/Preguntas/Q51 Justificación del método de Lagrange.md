---
type: exam-question
id: Q51
number: 51
original: "Обоснование метода Лагранжа (метода вариации произвольных постоянных)."
topic: "[[Método de Lagrange]]"
tags: [exam, ode/linear-inhomogeneous]
sources: ["[[Lec14.pdf#page=3]]", "[[Lec14-es#^s3]]", "[[Lec14.pdf#page=5]]", "[[Lec14-es#^s5]]", "[[Lec14.pdf#page=7]]", "[[Lec14-es#^s7]]", "[[Lec14.pdf#page=8]]", "[[Lec14-es#^s8]]", "[[Lec14.pdf#page=9]]", "[[Lec14-es#^s9]]", "[[Lec15.pdf#page=26]]", "[[Lec15-es#^s26]]"]
prereqs: ["[[Teorema que justifica el método de Lagrange]]", "[[Método de Lagrange]]", "[[Ejemplo — método de Lagrange para n = 2]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q51. Justificación del método de Lagrange (método de variación de las constantes arbitrarias).

> [!abstract] Respuesta en 30 segundos
> Teorema 3.4.2: si $\alpha_1,\dots,\alpha_n\in C^1(a,b)$ satisfacen el sistema $\sum_i\alpha_i'y_i^{(k)}=0$ para $k=0,\dots,n-2$ y $\sum_i\alpha_i'y_i^{(n-1)}=q$, donde $y_1,\dots,y_n$ es un SFS de (3.4.2), entonces $\psi=\alpha_1y_1+\dots+\alpha_ny_n$ es solución de (3.4.1) ([[Lec14.pdf#page=7|L14, diap. 7]]). Demostración: en $\psi',\dots,\psi^{(n-1)}$ los términos con $\alpha_i'$ son 0 y en $\psi^{(n)}$ valen $q$; la sustitución da $\sum\alpha_iL(y_i)+q=q$ ([[Lec14.pdf#page=8|L14, diap. 8]], [[Lec14.pdf#page=9|diap. 9]]).

## Respuesta detallada

### Teorema

![[Teorema que justifica el método de Lagrange#^thm]]

### Demostración

![[Teorema que justifica el método de Lagrange#^proof]]

### Método

![[Método de Lagrange#^algo]]

### Ejemplo

![[Ejemplo — método de Lagrange para n = 2#^example]]

> [!gap] Resolubilidad del sistema para $\alpha_i'$
> Las diapositivas no explican por qué el sistema del teorema 3.4.2 tiene solución ([[Lec14.pdf#page=7|L14, diap. 7]]).

## Esquema de la respuesta (qué decir, por orden)

1. La idea: buscar $\psi=\sum\alpha_i(t)y_i$.
2. El sistema para $\alpha_i'$ (teorema 3.4.2).
3. Derivadas sucesivas de $\psi$: los términos con $\alpha_i'$ dan 0, y en $\psi^{(n)}$ dan $q$.
4. Sustitución: $L(\psi)=q$.
5. Ejemplo $n=2$ (regla de Cramer).

## Qué más pueden preguntar

- Ejemplo $n=2$ ([[Lec14.pdf#page=9|L14, diap. 9]]).
- La solución general: por el teorema 3.4.1 ([[Lec14.pdf#page=5|L14, diap. 5]]).
- El método de Lagrange para sistemas — Q60 ([[Lec15.pdf#page=26|L15, diap. 26]]).

## Errores típicos

- En el ejemplo $n=2$ la pizarra tiene un signo erróneo: lo correcto es $\alpha_2'=+\frac{x_1f}{W}$ ⟦M-L14P09⟧ ([[Lec14.pdf#page=9|L14, diap. 9]]).
- El objetivo de la lección habla de coeficientes constantes, pero el teorema 3.4.2 también vale para $p_i(t)$ variables ⟦A-L14P03⟧ ([[Lec14.pdf#page=3|L14, diap. 3]]).

## Preguntas relacionadas

- [[Q50 Solución general de una EDLNH-n]] — Solución general de una ecuación diferencial lineal no homogénea de orden n.
- [[Q60 Justificación del método de Lagrange para sistemas lineales]] — Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).
- [[Q45 Teorema de la solución general de una EDLH-n]] — Teorema de la solución general de una EDLH-n.

## Tarjetas

#flashcards/ode

¿El sistema para $\alpha_i'$ en el método de Lagrange?::$\sum\alpha_i'y_i^{(k)}=0$, $k=0,\dots,n-2$; $\sum\alpha_i'y_i^{(n-1)}=q$ ([[Lec14.pdf#page=7|L14, diap. 7]])
¿$\alpha_1'$, $\alpha_2'$ para $n=2$?::$\alpha_1'=-\frac{x_2f}{W}$, $\alpha_2'=+\frac{x_1f}{W}$, $W=x_1x_2'-x_2x_1'$ (el signo de $\alpha_2'$ en la pizarra es erróneo) ([[Lec14.pdf#page=9|L14, diap. 9]])

## Fuentes

- [[Lec14.pdf#page=3|L14, diap. 3]] · [[Lec14-es#^s3|transcripción Lec14, diapositiva 3]]
- [[Lec14.pdf#page=5|L14, diap. 5]] · [[Lec14-es#^s5|transcripción Lec14, diapositiva 5]]
- [[Lec14.pdf#page=7|L14, diap. 7]] · [[Lec14-es#^s7|transcripción Lec14, diapositiva 7]]
- [[Lec14.pdf#page=8|L14, diap. 8]] · [[Lec14-es#^s8|transcripción Lec14, diapositiva 8]]
- [[Lec14.pdf#page=9|L14, diap. 9]] · [[Lec14-es#^s9|transcripción Lec14, diapositiva 9]]
- [[Lec15.pdf#page=26|L15, diap. 26]] · [[Lec15-es#^s26|transcripción Lec15, diapositiva 26]]

Notas: [[Teorema que justifica el método de Lagrange]], [[Método de Lagrange]], [[Ejemplo — método de Lagrange para n = 2]]
