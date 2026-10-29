---
id: lagrange-method
type: method
status: verified
tags:
- ode/linear-inhomogeneous
---
# Método de Lagrange

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Método de Lagrange.md`](<../../../diffeq/es/Conceptos/Método de Lagrange.md>). Edite la fuente, no este archivo.

Se aplica a una [[Ecuación lineal no homogénea de orden n|ecuación lineal no homogénea de orden $`n`$]] (3.4.1) cuando se conoce un SFS $`y_1,\dots,y_n`$ de la ecuación homogénea asociada (3.4.2). ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7))

<a id="algo"></a>

> [!TIP]
> **Algoritmo (según los teoremas 3.4.2 y 3.4.1)**
>
> 1. Buscamos una solución particular de la forma $`\psi=\alpha_1(t)y_1+\dots+\alpha_n(t)y_n`$, donde $`\alpha_1',\dots,\alpha_n'`$ satisfacen el sistema del teorema 3.4.2 (las primeras $`n-1`$ ecuaciones valen $`0`$, la última $`q`$). ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7))
> 2. Del sistema hallamos $`\alpha_i'(t)`$ e integramos: $`\alpha_i(t)=\int\alpha_i'(t)dt+C_i`$ (así se hace en el ejemplo para $`n=2`$). ([L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9))
> 3. Por el [teorema 3.4.1](<Teorema de la solución general de una EDLNH-n.md>) la solución general es $`x(t)=\psi(t)+c_1y_1(t)+\dots+c_ny_n(t)`$. ([L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5))

Ejemplo: [Ejemplo — método de Lagrange para n = 2](<../Ejemplos/Ejemplo — método de Lagrange para n = 2.md>).

> [!WARNING]
> **⟦A-L14P03⟧ «Con coeficientes constantes» en el objetivo de la lección (abierto)**
>
> Objetivo de la lección: «Conoceremos el método de variación de las constantes arbitrarias para obtener una solución de una ecuación lineal no homogénea de orden $`n`$ con coeficientes constantes», pero en (3.4.1) y en el teorema 3.4.2 los coeficientes $`p_i(t)`$ son variables; la demostración no usa que sean constantes. ([L14, diap. 3](../Fuentes/Texto/Lec14-es.md#s3))

> [!IMPORTANT]
> **La resolubilidad del sistema para $`\alpha_i'`$ no se discute en las diapositivas**
>
> Las diapositivas no explican por qué el sistema del teorema 3.4.2 tiene solución.

> [!NOTE]
> **Complemento fuera del material de las clases**
>
> El determinante del sistema para $`\alpha_1',\dots,\alpha_n'`$ es el wronskiano del SFS $`y_1,\dots,y_n`$; no se anula ([corolario 3.2.2](<Teorema de las propiedades del wronskiano.md>)), así que el sistema tiene solución única para cada $`t`$.
> Estado: needs-check; esto no aparece en las diapositivas.
