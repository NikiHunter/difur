---
id: lagrange-method
type: method
aliases: [variación de las constantes arbitrarias, variación de constantes para una EDLNH-n, variación de parámetros]
tags: [ode/linear-inhomogeneous]
sources: ["[[Lec14.pdf#page=3]]", "[[Lec14-es#^s3]]", "[[Lec14.pdf#page=5]]", "[[Lec14-es#^s5]]", "[[Lec14.pdf#page=7]]", "[[Lec14-es#^s7]]", "[[Lec14.pdf#page=9]]", "[[Lec14-es#^s9]]"]
prereqs: ["[[Ecuación lineal no homogénea de orden n]]", "[[Teorema que justifica el método de Lagrange]]", "[[Teorema de la solución general de una EDLNH-n]]", "[[Wronskiano]]"]
used_in: ["[[Ejemplo — método de Lagrange para n = 2]]"]
status: verified
---
# Método de Lagrange

Se aplica a una [[Ecuación lineal no homogénea de orden n|ecuación lineal no homogénea de orden $n$]] (3.4.1) cuando se conoce un SFS $y_1,\dots,y_n$ de la ecuación homogénea asociada (3.4.2). ([[Lec14.pdf#page=7|L14, diap. 7]])

> [!tip] Algoritmo (según los teoremas 3.4.2 y 3.4.1)
> 1. Buscamos una solución particular de la forma $\psi=\alpha_1(t)y_1+\dots+\alpha_n(t)y_n$, donde $\alpha_1',\dots,\alpha_n'$ satisfacen el sistema del teorema 3.4.2 (las primeras $n-1$ ecuaciones valen $0$, la última $q$). ([[Lec14.pdf#page=7|L14, diap. 7]])
> 2. Del sistema hallamos $\alpha_i'(t)$ e integramos: $\alpha_i(t)=\int\alpha_i'(t)dt+C_i$ (así se hace en el ejemplo para $n=2$). ([[Lec14.pdf#page=9|L14, diap. 9]])
> 3. Por el [[Teorema de la solución general de una EDLNH-n|teorema 3.4.1]] la solución general es $x(t)=\psi(t)+c_1y_1(t)+\dots+c_ny_n(t)$. ([[Lec14.pdf#page=5|L14, diap. 5]])

^algo

Ejemplo: [[Ejemplo — método de Lagrange para n = 2]].

> [!warning] ⟦A-L14P03⟧ «Con coeficientes constantes» en el objetivo de la lección (abierto)
> Objetivo de la lección: «Conoceremos el método de variación de las constantes arbitrarias para obtener una solución de una ecuación lineal no homogénea de orden $n$ con coeficientes constantes», pero en (3.4.1) y en el teorema 3.4.2 los coeficientes $p_i(t)$ son variables; la demostración no usa que sean constantes. ([[Lec14.pdf#page=3|L14, diap. 3]])

> [!gap] La resolubilidad del sistema para $\alpha_i'$ no se discute en las diapositivas
> Las diapositivas no explican por qué el sistema del teorema 3.4.2 tiene solución.

> [!external] Complemento fuera del material de las clases
> El determinante del sistema para $\alpha_1',\dots,\alpha_n'$ es el wronskiano del SFS $y_1,\dots,y_n$; no se anula ([[Teorema de las propiedades del wronskiano|corolario 3.2.2]]), así que el sistema tiene solución única para cada $t$.
> Estado: needs-check; esto no aparece en las diapositivas.
