---
id: constant-coefficient-equation
type: definition
status: needs-check
tags:
- ode/constant-coefficients
---
# Ecuación lineal homogénea con coeficientes constantes

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Ecuación lineal homogénea con coeficientes constantes.md`](<../../../diffeq/es/Conceptos/Ecuación lineal homogénea con coeficientes constantes.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **La ecuación del §3 «Método de Euler»**
>
> ```math
> L(x):=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx,\qquad L(x)=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx=0.
> ```
> ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8), [diap. 15](../Fuentes/Texto/Lec13-es.md#s15))

Objetivo de la lección: «Daremos una serie de enunciados que justifican el método de Euler para resolver una ecuación lineal homogénea de orden $`n`$ con coeficientes constantes». ([L13, diap. 3](../Fuentes/Texto/Lec13-es.md#s3))

> [!WARNING]
> **⟦A-L13P08⟧ Las diapositivas del §3 no dicen que los coeficientes sean constantes (abierto)**
>
> En las fórmulas de la diapositiva 8 los coeficientes se denotan $`a_1,\dots,a_n`$ (no $`p_i(t)`$), pero que son constantes solo se dice en el objetivo de la lección. Además, en el lema 3.3.2 la raíz se denota $`\lambda_0`$ y en las funciones $`\lambda`$. ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))

Se resuelve por el [método de Euler](<Método de Euler.md>) mediante el [polinomio característico](<Polinomio característico.md>). ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16))
