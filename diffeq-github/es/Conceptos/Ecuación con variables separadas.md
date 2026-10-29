---
id: separated-variables
type: definition
status: verified
tags:
- ode/first-order-methods
---
# Ecuación con variables separadas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Ecuación con variables separadas.md`](<../../../diffeq/es/Conceptos/Ecuación con variables separadas.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Ecuación con variables separadas (según la diapositiva)**
>
> ```math
> G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\qquad m\in C(a,b),\qquad n\in C(\alpha,\beta),
> ```
> ```math
> (x_0,y_0)\in G,\qquad m^2(x_0)+n^2(y_0)\neq0,
> ```
> ```math
> \boxed{m(x)dx+n(y)dy=0}
> ```
> ([L3, diap. 5](../Fuentes/Texto/Lec03-es.md#s5))

Es el primero de los cuatro tipos integrables de ED de primer orden: ecuaciones con variables separadas, ecuaciones de variables separables, ecuaciones exactas y el factor integrante. ([L3, diap. 4](../Fuentes/Texto/Lec03-es.md#s4))

<a id="algo"></a>

> [!TIP]
> **Integral general (observación en la pizarra)**
>
> ```math
> \int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C
> ```
> — la integral general; «la forma estándar de la integral general para ecuaciones de variables separables» ⟦A-L03P06⟧. ([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6))

> [!WARNING]
> **⟦A-L03P06⟧ ¿«Separables» o «separadas»?**
>
> La observación está en la demostración del teorema 1.3.1 sobre la ecuación con variables **separadas**, pero el rótulo de la pizarra dice «para ecua-ciones de variables sepa-rables». Quizá se quiere decir que la misma forma se usa también tras separar las variables. Se transcribe como en la pizarra. ([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6))

Véase el resultado principal: [Teorema de la integral de una ecuación con variables separadas](<Teorema de la integral de una ecuación con variables separadas.md>).
