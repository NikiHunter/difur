---
id: lagrange-method-systems
type: method
status: verified
tags:
- ode/linear-systems
---
# Método de Lagrange para sistemas lineales

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Método de Lagrange para sistemas lineales.md`](<../../../diffeq/es/Conceptos/Método de Lagrange para sistemas lineales.md>). Edite la fuente, no este archivo.

Se aplica a un [sistema lineal no homogéneo](<Sistema lineal no homogéneo.md>) (4.3.1) cuando se conoce una matriz fundamental $`\Phi(t)`$ del sistema homogéneo (4.3.2). ([L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26))

<a id="algo"></a>

> [!TIP]
> **Método de Lagrange (variación de la constante arbitraria) — diapositiva**
>
> Buscaremos una solución particular del sistema (4.3.1) de la forma
> ```math
> \varphi(t)=\Phi(t)\cdot\alpha(t),\qquad\alpha\in C^1([a,b])\ \text{— función vectorial},
> ```
> y $`\Phi(t)`$ es una matriz fundamental del sistema (4.3.2).
> ```math
> \mathbb{P}\varphi+Q=\frac{d\varphi}{dt}=\frac{d\Phi}{dt}\alpha+\Phi\frac{d\alpha}{dt}=\mathbb{P}\Phi\alpha+\Phi\frac{d\alpha}{dt}=\mathbb{P}\varphi+\Phi\frac{d\alpha}{dt},
> ```
> ```math
> \Phi\frac{d\alpha}{dt}=Q\qquad\Bigl(\text{a mano:}\ \Phi^{-1}\Bigl(\Phi\frac{d\alpha}{dt}\Bigr)=\Phi^{-1}Q\Bigr),
> ```
> ```math
> \det\Phi(t)\neq0\ \Rightarrow\ \exists\,\Phi^{-1}(t)\in C([a,b])\ \Rightarrow\ \frac{d\alpha}{dt}=\Phi^{-1}Q,\qquad\alpha=\int\Phi^{-1}Q\,dt\ \Rightarrow\ \boxed{\varphi=\Phi\int\Phi^{-1}Q\,dt}.
> ```
> ([L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26))

El cálculo usa $`\dfrac{d\Phi}{dt}=\mathbb{P}\Phi`$ ([teorema 4.2.6](<Teorema de las propiedades de la matriz fundamental.md>)) y $`\det\Phi\neq0`$ ([corolario del teorema 4.2.2](<Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md>)). La solución general es $`x=\Phi c+\varphi`$ por el [teorema 4.3.1](<Teorema de la solución general de un sistema lineal no homogéneo.md>). ([L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23), [diap. 15](../Fuentes/Texto/Lec15-es.md#s15), [diap. 24](../Fuentes/Texto/Lec15-es.md#s24))

Ejemplo: [Ejemplo — método de Lagrange para un sistema con n = 1](<../Ejemplos/Ejemplo — método de Lagrange para un sistema con n = 1.md>).
