---
id: direction-field
type: definition
aliases: [elemento del campo de direcciones, campo de direcciones de una ecuación]
tags: [ode/first-order]
sources: ["[[Lec01.pdf#page=15]]", "[[Lec01-es#^s15]]", "[[Lec01.pdf#page=16]]", "[[Lec01-es#^s16]]", "[[Lec01.pdf#page=17]]", "[[Lec01-es#^s17]]"]
prereqs: ["[[Curva integral]]"]
used_in: ["[[Método de las isoclinas]]", "[[Ejemplo — campo de direcciones de y′ = x²∕y²]]", "[[Teorema de los elementos del campo de direcciones y las curvas integrales]]"]
status: verified
---
# Campo de direcciones

> [!definition] Campo de direcciones (según las diapositivas)
> Consideremos una EDO de primer orden $\dfrac{dy}{dx}=f(x,y)$, $f:G\to\mathbb{R}$, $G\subset\mathbb{R}^2$.
> - Si $y=y(x)$ es solución de la ecuación, entonces la curva integral correspondiente (la gráfica de la solución $y=y(x)$) tiene en cada uno de sus puntos $(x,y(x))$ una tangente de pendiente $k=\dfrac{dy}{dx}=f(x,y(x))$. ([[Lec01.pdf#page=15|L1, diap. 15]])
> - Por cada punto $(x,y)$ del dominio $G\subset\mathbb{R}^2$ se puede trazar un segmento corto de pendiente $k$. ([[Lec01.pdf#page=15|L1, diap. 15]], [[Lec01.pdf#page=17|diap. 17]])
> - Haciendo esta construcción en todos los nodos de una malla rectangular del dominio $G\subset\mathbb{R}^2$, obtenemos una imagen del **campo de direcciones**. ([[Lec01.pdf#page=17|L1, diap. 17]])
> - Si los nodos de la malla están «suficientemente próximos», el campo de direcciones da una imagen completa del comportamiento de las curvas integrales. ([[Lec01.pdf#page=17|L1, diap. 17]])

^def

En la pizarra: $y'=f(x,y)$, $f\in C(G)$, $\boxed{y'(x_0)=f(x_0,y_0)=k}$, donde $k$ es la $\operatorname{tg}$ del ángulo de inclinación de la tangente; la figura muestra la curva integral $y=y(x)$ y segmentos cortos del campo en puntos del dominio $G$. ([[Lec01.pdf#page=16|L1, diap. 16]])

![[Lec01_с16_поле_направлений.png]]

Ejemplo de las diapositivas: [[Ejemplo — campo de direcciones de y′ = x²∕y²]].
