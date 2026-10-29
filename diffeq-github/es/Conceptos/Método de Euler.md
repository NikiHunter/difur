---
id: euler-method
type: method
status: verified
tags:
- ode/constant-coefficients
---
# Método de Euler

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Método de Euler.md`](<../../../diffeq/es/Conceptos/Método de Euler.md>). Edite la fuente, no este archivo.

Se aplica a una [[Ecuación lineal homogénea con coeficientes constantes|ecuación lineal homogénea de orden $`n`$ con coeficientes constantes]] $`L(x)=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx=0`$; el objetivo es hallar un SFS (por el [teorema 3.2.4](<Teorema de la solución general de una EDLH-n.md>) eso basta). ([L13, diap. 15](../Fuentes/Texto/Lec13-es.md#s15), [diap. 4](../Fuentes/Texto/Lec13-es.md#s4))

<a id="algo"></a>

> [!TIP]
> **Justificación del método de Euler (diapositiva)**
>
> 1. Hallamos todas las raíces del polinomio característico $`p_n(\lambda)`$;
> 2. $`\forall i`$ $`\lambda_i\in\mathbb{R}`$ y $`\lambda_1\neq\lambda_2\neq\dots\neq\lambda_n`$. Entonces las funciones $`e^{\lambda_1t},\dots,e^{\lambda_nt}`$ forman un SFS.
> 3. $`\forall i`$ $`\lambda_i\in\mathbb{R}`$ y $`\lambda_0`$ es raíz de multiplicidad $`m>1`$. Entonces las $`m`$ funciones $`e^{\lambda_0t},te^{\lambda_0t},t^2e^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}`$ son soluciones linealmente independientes de la ecuación.
> 4. $`\lambda_0=\alpha\pm\beta i`$ es un par de raíces complejas de $`p_n(\lambda)`$. Entonces las funciones $`e^{\alpha t}\cos(\beta t)`$ y $`e^{\alpha t}\sin(\beta t)`$ son soluciones linealmente independientes de la ecuación.
> 5. $`\lambda_0=\alpha\pm\beta i`$ es un par de raíces complejas de $`p_n(\lambda)`$ de multiplicidad $`m>1`$. Entonces las $`2m`$ funciones $`e^{\alpha t}\cos(\beta t),\ e^{\alpha t}\sin(\beta t),\ te^{\alpha t}\cos(\beta t),\ te^{\alpha t}\sin(\beta t),\ \dots,\ t^{m-1}e^{\alpha t}\cos(\beta t),\ t^{m-1}e^{\alpha t}\sin(\beta t)`$ son soluciones linealmente independientes de la ecuación.
>
> ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16))

Objetivo de la lección: «Daremos una serie de enunciados que justifican el método de Euler» — son el [lema 3.3.1](<Polinomio característico.md>), el [lema 3.3.2](<Lema de la raíz múltiple del polinomio característico.md>), el [lema 3.3.3](<Lema de la independencia lineal de los cuasimonomios.md>), el [lema 3.3.4](<Sistema fundamental real de soluciones.md>) y el análisis de un par de raíces complejas. ([L13, diap. 3](../Fuentes/Texto/Lec13-es.md#s3), [diap. 17](../Fuentes/Texto/Lec13-es.md#s17))

> [!IMPORTANT]
> **Los puntos 2–5 de la diapositiva se dan sin demostración**
>
> En la diapositiva 16 los enunciados se enumeran sin deducción; las diapositivas no indican qué lema justifica cada punto. El punto 5 (raíces complejas múltiples) no se analiza por separado.

> [!NOTE]
> **Complemento fuera del material de las clases**
>
> Los puntos suelen deducirse así: punto 2 — lemas 3.3.1 y 3.3.3; punto 3 — lemas 3.3.2 y 3.3.3; punto 4 — lema 3.3.4 con $`y_{1,2}=e^{(\alpha\pm i\beta)t}`$ (pizarra 17); punto 5 — lema 3.3.2 para una raíz compleja, lema 3.3.3 y el lema 3.3.4 aplicado por parejas a $`t^ke^{(\alpha\pm i\beta)t}`$. Reuniendo todas las raíces se obtienen $`n`$ funciones (la suma de las multiplicidades es $`n`$).
> Estado: needs-check; esto no aparece en las diapositivas.
