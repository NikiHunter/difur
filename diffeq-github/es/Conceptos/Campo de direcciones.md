---
id: direction-field
type: definition
status: verified
tags:
- ode/first-order
---
# Campo de direcciones

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Campo de direcciones.md`](<../../../diffeq/es/Conceptos/Campo de direcciones.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Campo de direcciones (según las diapositivas)**
>
> Consideremos una EDO de primer orden $`\dfrac{dy}{dx}=f(x,y)`$, $`f:G\to\mathbb{R}`$, $`G\subset\mathbb{R}^2`$.
> - Si $`y=y(x)`$ es solución de la ecuación, entonces la curva integral correspondiente (la gráfica de la solución $`y=y(x)`$) tiene en cada uno de sus puntos $`(x,y(x))`$ una tangente de pendiente $`k=\dfrac{dy}{dx}=f(x,y(x))`$. ([L1, diap. 15](../Fuentes/Texto/Lec01-es.md#s15))
> - Por cada punto $`(x,y)`$ del dominio $`G\subset\mathbb{R}^2`$ se puede trazar un segmento corto de pendiente $`k`$. ([L1, diap. 15](../Fuentes/Texto/Lec01-es.md#s15), [diap. 17](../Fuentes/Texto/Lec01-es.md#s17))
> - Haciendo esta construcción en todos los nodos de una malla rectangular del dominio $`G\subset\mathbb{R}^2`$, obtenemos una imagen del **campo de direcciones**. ([L1, diap. 17](../Fuentes/Texto/Lec01-es.md#s17))
> - Si los nodos de la malla están «suficientemente próximos», el campo de direcciones da una imagen completa del comportamiento de las curvas integrales. ([L1, diap. 17](../Fuentes/Texto/Lec01-es.md#s17))

En la pizarra: $`y'=f(x,y)`$, $`f\in C(G)`$, $`\boxed{y'(x_0)=f(x_0,y_0)=k}`$, donde $`k`$ es la $`\operatorname{tg}`$ del ángulo de inclinación de la tangente; la figura muestra la curva integral $`y=y(x)`$ y segmentos cortos del campo en puntos del dominio $`G`$. ([L1, diap. 16](../Fuentes/Texto/Lec01-es.md#s16))

![Lec01_с16_поле_направлений.png](../../../diffeq/Источники/Рисунки/Lec01_с16_поле_направлений.png)

Ejemplo de las diapositivas: [Ejemplo — campo de direcciones de y′ = x²∕y²](<../Ejemplos/Ejemplo — campo de direcciones de y′ = x²∕y².md>).
