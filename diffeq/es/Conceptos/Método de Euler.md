---
id: euler-method
type: method
aliases: [justificación del método de Euler, método de Euler para una EDLH-n]
tags: [ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=3]]", "[[Lec13-es#^s3]]", "[[Lec13.pdf#page=4]]", "[[Lec13-es#^s4]]", "[[Lec13.pdf#page=15]]", "[[Lec13-es#^s15]]", "[[Lec13.pdf#page=16]]", "[[Lec13-es#^s16]]", "[[Lec13.pdf#page=17]]", "[[Lec13-es#^s17]]"]
prereqs: ["[[Ecuación lineal homogénea con coeficientes constantes]]", "[[Polinomio característico]]", "[[Lema de la raíz múltiple del polinomio característico]]", "[[Lema de la independencia lineal de los cuasimonomios]]", "[[Sistema fundamental real de soluciones]]", "[[Teorema de la solución general de una EDLH-n]]"]
used_in: []
status: verified
---
# Método de Euler

Se aplica a una [[Ecuación lineal homogénea con coeficientes constantes|ecuación lineal homogénea de orden $n$ con coeficientes constantes]] $L(x)=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx=0$; el objetivo es hallar un SFS (por el [[Teorema de la solución general de una EDLH-n|teorema 3.2.4]] eso basta). ([[Lec13.pdf#page=15|L13, diap. 15]], [[Lec13.pdf#page=4|diap. 4]])

> [!tip] Justificación del método de Euler (diapositiva)
> 1. Hallamos todas las raíces del polinomio característico $p_n(\lambda)$;
> 2. $\forall i$ $\lambda_i\in\mathbb{R}$ y $\lambda_1\neq\lambda_2\neq\dots\neq\lambda_n$. Entonces las funciones $e^{\lambda_1t},\dots,e^{\lambda_nt}$ forman un SFS.
> 3. $\forall i$ $\lambda_i\in\mathbb{R}$ y $\lambda_0$ es raíz de multiplicidad $m>1$. Entonces las $m$ funciones $e^{\lambda_0t},te^{\lambda_0t},t^2e^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}$ son soluciones linealmente independientes de la ecuación.
> 4. $\lambda_0=\alpha\pm\beta i$ es un par de raíces complejas de $p_n(\lambda)$. Entonces las funciones $e^{\alpha t}\cos(\beta t)$ y $e^{\alpha t}\sin(\beta t)$ son soluciones linealmente independientes de la ecuación.
> 5. $\lambda_0=\alpha\pm\beta i$ es un par de raíces complejas de $p_n(\lambda)$ de multiplicidad $m>1$. Entonces las $2m$ funciones $e^{\alpha t}\cos(\beta t),\ e^{\alpha t}\sin(\beta t),\ te^{\alpha t}\cos(\beta t),\ te^{\alpha t}\sin(\beta t),\ \dots,\ t^{m-1}e^{\alpha t}\cos(\beta t),\ t^{m-1}e^{\alpha t}\sin(\beta t)$ son soluciones linealmente independientes de la ecuación.
>
> ([[Lec13.pdf#page=16|L13, diap. 16]])

^algo

Objetivo de la lección: «Daremos una serie de enunciados que justifican el método de Euler» — son el [[Polinomio característico|lema 3.3.1]], el [[Lema de la raíz múltiple del polinomio característico|lema 3.3.2]], el [[Lema de la independencia lineal de los cuasimonomios|lema 3.3.3]], el [[Sistema fundamental real de soluciones|lema 3.3.4]] y el análisis de un par de raíces complejas. ([[Lec13.pdf#page=3|L13, diap. 3]], [[Lec13.pdf#page=17|diap. 17]])

> [!gap] Los puntos 2–5 de la diapositiva se dan sin demostración
> En la diapositiva 16 los enunciados se enumeran sin deducción; las diapositivas no indican qué lema justifica cada punto. El punto 5 (raíces complejas múltiples) no se analiza por separado.

> [!external] Complemento fuera del material de las clases
> Los puntos suelen deducirse así: punto 2 — lemas 3.3.1 y 3.3.3; punto 3 — lemas 3.3.2 y 3.3.3; punto 4 — lema 3.3.4 con $y_{1,2}=e^{(\alpha\pm i\beta)t}$ (pizarra 17); punto 5 — lema 3.3.2 para una raíz compleja, lema 3.3.3 y el lema 3.3.4 aplicado por parejas a $t^ke^{(\alpha\pm i\beta)t}$. Reuniendo todas las raíces se obtienen $n$ funciones (la suma de las multiplicidades es $n$).
> Estado: needs-check; esto no aparece en las diapositivas.
