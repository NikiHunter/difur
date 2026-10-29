---
id: characteristic-polynomial
type: definition
aliases: [definición 3.3.1, lema 3.3.1, "p_n(λ)", raíces del polinomio característico]
tags: [ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=8]]", "[[Lec13-es#^s8]]", "[[Lec13.pdf#page=12]]", "[[Lec13-es#^s12]]", "[[Lec13.pdf#page=15]]", "[[Lec13-es#^s15]]"]
prereqs: ["[[Ecuación lineal homogénea con coeficientes constantes]]"]
used_in: ["[[Cuasimonomio]]", "[[Lema de la raíz múltiple del polinomio característico]]", "[[Método de Euler]]", "[[Sistema fundamental real de soluciones]]"]
status: verified
---
# Polinomio característico

$$
L(e^{\lambda t})=\lambda^ne^{\lambda t}+a_1\lambda^{n-1}e^{\lambda t}+\dots+a_ne^{\lambda t}=e^{\lambda t}p_n(\lambda)
$$
([[Lec13.pdf#page=8|L13, diap. 8]])

> [!definition] Definición 3.3.1
> $p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n$ se llama **polinomio característico**. ([[Lec13.pdf#page=8|L13, diap. 8]])

^def

> [!theorem] Lema 3.3.1
> $$
> x(t)=e^{\lambda t}\ \text{es solución de la EDLH-}n\quad\Leftrightarrow\quad p_n(\lambda)=0.
> $$
> ([[Lec13.pdf#page=8|L13, diap. 8]])

^thm

> [!gap] No hay una demostración aparte del lema 3.3.1
> Sobre el lema la diapositiva solo escribe la identidad $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$.

> [!tip] Raíces de $p_n(\lambda)$: cuatro casos (pizarra)
> 1. Todas las raíces $\in\mathbb{R}$, $\lambda_i\neq\lambda_j$ si $i\neq j$, y son simples.
> 2. Todas las raíces $\in\mathbb{R}$, pero entre ellas hay múltiples.
> 3. Hay raíces $\in\mathbb{C}$: $\lambda_1=\alpha+i\beta$, $\lambda_2=\alpha-i\beta$, pero no son múltiples.
> 4. Hay raíces $\in\mathbb{C}$ y entre ellas hay múltiples.
>
> ([[Lec13.pdf#page=15|L13, diap. 15]])

^cases

Observación (manuscrita): las raíces de $p_n(\lambda)$ pueden ser complejas $\Rightarrow$ $\lambda\in\mathbb{C}$ $\Rightarrow$ los enunciados de los lemas 3.3.1–3.3.3 siguen siendo válidos. ([[Lec13.pdf#page=12|L13, diap. 12]])
