---
id: separation-of-variables
type: method
status: verified
tags:
- ode/first-order-methods
---
# Separación de variables

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Separación de variables.md`](<../../../diffeq/es/Conceptos/Separación de variables.md>). Edite la fuente, no este archivo.

Se aplica a una [ecuación de variables separables](<Ecuación de variables separables.md>) $`m_1(x)n_1(y)dx+m_2(x)n_2(y)dy=0`$. ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7))

<a id="algo"></a>

> [!TIP]
> **Algoritmo (según la diapositiva)**
>
> 1. Dividimos la ecuación entre $`m_2(x)n_1(y)`$ (anotación manuscrita «$`:\,m_2(x)n_1(y)`$»).
> 2. Consideremos la ecuación
> ```math
> \frac{m_1(x)}{m_2(x)}dx+\frac{n_2(y)}{n_1(y)}dy=0\quad\text{en el conjunto}\quad G\setminus\{(x,y):m_2(x)n_1(y)=0\}
> ```
> — es una ecuación con variables separadas; su integral general es $`\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C`$ (véase el [teorema 1.3.1](<Teorema de la integral de una ecuación con variables separadas.md>)).
> 3. Al dividir entre $`m_2(x)n_1(y)`$ podríamos haber perdido soluciones. Por eso comprobamos por separado dos «candidatas» a solución:
> ```math
> m_2(x)\equiv0\quad\text{y}\quad n_1(y)\equiv0.
> ```
> ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7), integral general — [L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6))
