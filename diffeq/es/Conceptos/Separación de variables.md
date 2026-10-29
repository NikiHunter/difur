---
id: separation-of-variables
type: method
aliases: [separar variables]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=6]]", "[[Lec03-es#^s6]]", "[[Lec03.pdf#page=7]]", "[[Lec03-es#^s7]]"]
prereqs: ["[[Ecuación de variables separables]]", "[[Ecuación con variables separadas]]"]
used_in: ["[[Resolución de la ecuación lineal de primer orden]]"]
status: verified
---
# Separación de variables

Se aplica a una [[Ecuación de variables separables|ecuación de variables separables]] $m_1(x)n_1(y)dx+m_2(x)n_2(y)dy=0$. ([[Lec03.pdf#page=7|L3, diap. 7]])

> [!tip] Algoritmo (según la diapositiva)
> 1. Dividimos la ecuación entre $m_2(x)n_1(y)$ (anotación manuscrita «$:\,m_2(x)n_1(y)$»).
> 2. Consideremos la ecuación
> $$
> \frac{m_1(x)}{m_2(x)}dx+\frac{n_2(y)}{n_1(y)}dy=0\quad\text{en el conjunto}\quad G\setminus\{(x,y):m_2(x)n_1(y)=0\}
> $$
> — es una ecuación con variables separadas; su integral general es $\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C$ (véase el [[Teorema de la integral de una ecuación con variables separadas|teorema 1.3.1]]).
> 3. Al dividir entre $m_2(x)n_1(y)$ podríamos haber perdido soluciones. Por eso comprobamos por separado dos «candidatas» a solución:
> $$
> m_2(x)\equiv0\quad\text{y}\quad n_1(y)\equiv0.
> $$
> ([[Lec03.pdf#page=7|L3, diap. 7]], integral general — [[Lec03.pdf#page=6|L3, diap. 6]])

^algo
