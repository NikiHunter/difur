---
id: lagrange-method-systems
type: method
aliases: [variación de la constante arbitraria para sistemas, "φ = Φ∫Φ⁻¹Q dt"]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=15]]", "[[Lec15-es#^s15]]", "[[Lec15.pdf#page=23]]", "[[Lec15-es#^s23]]", "[[Lec15.pdf#page=24]]", "[[Lec15-es#^s24]]", "[[Lec15.pdf#page=26]]", "[[Lec15-es#^s26]]"]
prereqs: ["[[Sistema lineal no homogéneo]]", "[[Teorema de las propiedades de la matriz fundamental]]", "[[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]", "[[Teorema de la solución general de un sistema lineal no homogéneo]]"]
used_in: ["[[Ejemplo — método de Lagrange para un sistema con n = 1]]", "[[Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)]]"]
status: verified
---
# Método de Lagrange para sistemas lineales

Se aplica a un [[Sistema lineal no homogéneo|sistema lineal no homogéneo]] (4.3.1) cuando se conoce una matriz fundamental $\Phi(t)$ del sistema homogéneo (4.3.2). ([[Lec15.pdf#page=26|L15, diap. 26]])

> [!tip] Método de Lagrange (variación de la constante arbitraria) — diapositiva
> Buscaremos una solución particular del sistema (4.3.1) de la forma
> $$
> \varphi(t)=\Phi(t)\cdot\alpha(t),\qquad\alpha\in C^1([a,b])\ \text{— función vectorial},
> $$
> y $\Phi(t)$ es una matriz fundamental del sistema (4.3.2).
> $$
> \mathbb{P}\varphi+Q=\frac{d\varphi}{dt}=\frac{d\Phi}{dt}\alpha+\Phi\frac{d\alpha}{dt}=\mathbb{P}\Phi\alpha+\Phi\frac{d\alpha}{dt}=\mathbb{P}\varphi+\Phi\frac{d\alpha}{dt},
> $$
> $$
> \Phi\frac{d\alpha}{dt}=Q\qquad\Bigl(\text{a mano:}\ \Phi^{-1}\Bigl(\Phi\frac{d\alpha}{dt}\Bigr)=\Phi^{-1}Q\Bigr),
> $$
> $$
> \det\Phi(t)\neq0\ \Rightarrow\ \exists\,\Phi^{-1}(t)\in C([a,b])\ \Rightarrow\ \frac{d\alpha}{dt}=\Phi^{-1}Q,\qquad\alpha=\int\Phi^{-1}Q\,dt\ \Rightarrow\ \boxed{\varphi=\Phi\int\Phi^{-1}Q\,dt}.
> $$
> ([[Lec15.pdf#page=26|L15, diap. 26]])

^algo

El cálculo usa $\dfrac{d\Phi}{dt}=\mathbb{P}\Phi$ ([[Teorema de las propiedades de la matriz fundamental|teorema 4.2.6]]) y $\det\Phi\neq0$ ([[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo|corolario del teorema 4.2.2]]). La solución general es $x=\Phi c+\varphi$ por el [[Teorema de la solución general de un sistema lineal no homogéneo|teorema 4.3.1]]. ([[Lec15.pdf#page=23|L15, diap. 23]], [[Lec15.pdf#page=15|diap. 15]], [[Lec15.pdf#page=24|diap. 24]])

Ejemplo: [[Ejemplo — método de Lagrange para un sistema con n = 1]].
