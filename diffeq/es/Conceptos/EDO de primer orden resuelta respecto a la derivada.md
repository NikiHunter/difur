---
id: ode-first-order-explicit
type: definition
aliases: [EDO de primer orden, ecuación (1.1.1), "dy/dx = f(x,y)"]
tags: [ode/first-order]
sources: ["[[Lec01.pdf#page=7]]", "[[Lec01-es#^s7]]", "[[Lec02.pdf#page=6]]", "[[Lec02-es#^s6]]"]
prereqs: ["[[Ecuación diferencial ordinaria]]"]
used_in: ["[[Ecuación lineal de primer orden]]", "[[Poligonal de Euler]]", "[[Método de las isoclinas]]", "[[Sistema normal]]", "[[Solución de una EDO en un intervalo]]", "[[Ecuación en forma simétrica]]"]
status: verified
---
# EDO de primer orden resuelta respecto a la derivada

> [!definition] Definición 1.1.1
> Sea $G\subset\mathbb{R}^2$ un dominio (anotación manuscrita en la diapositiva: «un conjunto abierto y conexo»). Consideremos $f:G\to\mathbb{R}$.
>
> Llamaremos **ecuación diferencial ordinaria (EDO) de primer orden resuelta respecto a la derivada** a una expresión de la forma
> $$
> \frac{dy}{dx}=f(x,y). \qquad (1.1.1)
> $$
> ([[Lec01.pdf#page=7|L1, diap. 7]])

^def

> [!tip] Observación de la diapositiva
> Dar una EDO equivale, de hecho, a dar $G$ y $f$. ([[Lec01.pdf#page=7|L1, diap. 7]])

La ecuación $y'=f(x,y)=\dfrac{dy}{dx}$ puede reescribirse como $dy-f(x,y)dx=0$ — un caso particular de una [[Ecuación en forma simétrica|ecuación en forma simétrica]] (anotación manuscrita). ([[Lec02.pdf#page=6|L2, diap. 6]])
