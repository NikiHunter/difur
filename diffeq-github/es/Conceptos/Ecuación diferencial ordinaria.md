---
id: ode-definition
type: definition
status: verified
tags:
- ode/first-order
---
# Ecuación diferencial ordinaria

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Ecuación diferencial ordinaria.md`](<../../../diffeq/es/Conceptos/Ecuación diferencial ordinaria.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Ecuación diferencial ordinaria (EDO)**
>
> ```math
> F(x,y,y',y'',\dots,y^{(n)})=0
> ```
> — una EDO de orden $`n`$. Aquí $`x\in D\subset\mathbb{R}`$; $`y:D\mapsto\mathbb{R}`$; $`y=y(x)`$ es la función incógnita, es decir, buscamos $`y`$ y estudiamos sus propiedades. ([L1, diap. 6](../Fuentes/Texto/Lec01-es.md#s6))

Las ecuaciones diferenciales se dividen en ecuaciones diferenciales ordinarias (EDO) y ecuaciones en derivadas parciales (EDP), o ecuaciones de la física matemática. ([L1, diap. 5](../Fuentes/Texto/Lec01-es.md#s5))

<a id="example"></a>

> **Ejemplo de la diapositiva**
>
> $`m\dfrac{d^2y}{dt^2}=F(t,y,y')`$ es una EDO de segundo orden (segunda ley de Newton, $`m\vec a=\vec F`$). ([L1, diap. 6](../Fuentes/Texto/Lec01-es.md#s6))
