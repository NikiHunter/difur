---
id: separated-variables
type: definition
aliases: [ecuaciones con variables separadas, "m(x)dx + n(y)dy = 0"]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=4]]", "[[Lec03-es#^s4]]", "[[Lec03.pdf#page=5]]", "[[Lec03-es#^s5]]", "[[Lec03.pdf#page=6]]", "[[Lec03-es#^s6]]"]
prereqs: ["[[Ecuación en forma simétrica]]"]
used_in: ["[[Separación de variables]]", "[[Teorema de la integral de una ecuación con variables separadas]]"]
status: verified
---
# Ecuación con variables separadas

> [!definition] Ecuación con variables separadas (según la diapositiva)
> $$
> G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\qquad m\in C(a,b),\qquad n\in C(\alpha,\beta),
> $$
> $$
> (x_0,y_0)\in G,\qquad m^2(x_0)+n^2(y_0)\neq0,
> $$
> $$
> \boxed{m(x)dx+n(y)dy=0}
> $$
> ([[Lec03.pdf#page=5|L3, diap. 5]])

^def

Es el primero de los cuatro tipos integrables de ED de primer orden: ecuaciones con variables separadas, ecuaciones de variables separables, ecuaciones exactas y el factor integrante. ([[Lec03.pdf#page=4|L3, diap. 4]])

> [!tip] Integral general (observación en la pizarra)
> $$
> \int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C
> $$
> — la integral general; «la forma estándar de la integral general para ecuaciones de variables separables» ⟦A-L03P06⟧. ([[Lec03.pdf#page=6|L3, diap. 6]])

^algo

> [!warning] ⟦A-L03P06⟧ ¿«Separables» o «separadas»?
> La observación está en la demostración del teorema 1.3.1 sobre la ecuación con variables **separadas**, pero el rótulo de la pizarra dice «para ecua-ciones de variables sepa-rables». Quizá se quiere decir que la misma forma se usa también tras separar las variables. Se transcribe como en la pizarra. ([[Lec03.pdf#page=6|L3, diap. 6]])

Véase el resultado principal: [[Teorema de la integral de una ecuación con variables separadas]].
