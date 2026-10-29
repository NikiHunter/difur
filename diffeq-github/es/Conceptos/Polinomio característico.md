---
id: characteristic-polynomial
type: definition
status: verified
tags:
- ode/constant-coefficients
---
# Polinomio característico

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Polinomio característico.md`](<../../../diffeq/es/Conceptos/Polinomio característico.md>). Edite la fuente, no este archivo.

```math
L(e^{\lambda t})=\lambda^ne^{\lambda t}+a_1\lambda^{n-1}e^{\lambda t}+\dots+a_ne^{\lambda t}=e^{\lambda t}p_n(\lambda)
```
([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))

<a id="def"></a>

> **Definición 3.3.1**
>
> $`p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n`$ se llama **polinomio característico**. ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))

<a id="thm"></a>

> **Lema 3.3.1**
>
> ```math
> x(t)=e^{\lambda t}\ \text{es solución de la EDLH-}n\quad\Leftrightarrow\quad p_n(\lambda)=0.
> ```
> ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))

> [!IMPORTANT]
> **No hay una demostración aparte del lema 3.3.1**
>
> Sobre el lema la diapositiva solo escribe la identidad $`L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)`$.

<a id="cases"></a>

> [!TIP]
> **Raíces de $`p_n(\lambda)`$: cuatro casos (pizarra)**
>
> 1. Todas las raíces $`\in\mathbb{R}`$, $`\lambda_i\neq\lambda_j`$ si $`i\neq j`$, y son simples.
> 2. Todas las raíces $`\in\mathbb{R}`$, pero entre ellas hay múltiples.
> 3. Hay raíces $`\in\mathbb{C}`$: $`\lambda_1=\alpha+i\beta`$, $`\lambda_2=\alpha-i\beta`$, pero no son múltiples.
> 4. Hay raíces $`\in\mathbb{C}`$ y entre ellas hay múltiples.
>
> ([L13, diap. 15](../Fuentes/Texto/Lec13-es.md#s15))

Observación (manuscrita): las raíces de $`p_n(\lambda)`$ pueden ser complejas $`\Rightarrow`$ $`\lambda\in\mathbb{C}`$ $`\Rightarrow`$ los enunciados de los lemas 3.3.1–3.3.3 siguen siendo válidos. ([L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12))
