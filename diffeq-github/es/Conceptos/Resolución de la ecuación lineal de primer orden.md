---
id: linear-first-order-method
type: method
status: verified
tags:
- ode/first-order-methods
---
# Resolución de la ecuación lineal de primer orden

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Resolución de la ecuación lineal de primer orden.md`](<../../../diffeq/es/Conceptos/Resolución de la ecuación lineal de primer orden.md>). Edite la fuente, no este archivo.

Se aplica a una [ecuación lineal](<Ecuación lineal de primer orden.md>) $`y'=p(x)y+q(x)`$. En las pizarras la fórmula de la solución general se deduce con la sustitución $`y=u\cdot v`$ (las pizarras no dan nombre al método). ([L4, diap. 5](../Fuentes/Texto/Lec04-es.md#s5))

<a id="algo"></a>

> [!TIP]
> **Algoritmo (pizarras)**
>
> 1. $`y'=p(x)y+q(x)`$; hagamos $`y(x)=u(x)\cdot v(x)`$:
> ```math
> u'\cdot v+v'\cdot u=p(x)uv+q(x)\quad\Rightarrow\quad u'v+u\,(v'-p\cdot v)=q.
> ```
> 2. Elegimos $`v`$ de modo que $`v'-pv=0`$:
> ```math
> v'-pv=\frac{dv}{dx}-p\cdot v=0\ \Rightarrow\ \frac{dv}{v}=p(x)dx\ \Rightarrow\ \ln|v|=\int p(x)dx+C\qquad(*)
> ```
> Nos basta con una función $`v`$ así. Por eso hacemos $`C=0`$ en $`(*)`$ $`\Rightarrow`$ $`\boxed{v(x)=e^{\int p(x)dx}}`$ $`\Rightarrow`$ $`u'\cdot v=q(x)`$, y la función $`v`$ ya la conocemos. ([L4, diap. 5](../Fuentes/Texto/Lec04-es.md#s5))
> 3. $`\dfrac{du}{dx}\cdot v=q(x)`$ $`\Rightarrow`$ $`du=v^{-1}(x)\cdot q(x)dx`$ $`\Rightarrow`$ $`\boxed{u(x)=\displaystyle\int\frac{q(x)}{v(x)}dx+C}`$.
> 4. Así, $`y=u\cdot v`$, $`v(x)=e^{\int p(x)dx}`$ $`\Rightarrow`$ $`\dfrac{1}{v(x)}=e^{-\int p(x)dx}`$, $`u(x)=\displaystyle\int e^{-\int p(x)dx}\cdot q(x)dx+C`$
> ```math
> \Rightarrow\quad\boxed{y=e^{\int p(x)dx}\cdot\Bigl[C+\int e^{-\int p(x)dx}\cdot q(x)dx\Bigr]}
> ```
> ([L4, diap. 6](../Fuentes/Texto/Lec04-es.md#s6))
