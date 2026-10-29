---
id: homogeneous-linear-ode-n
type: definition
status: verified
tags:
- ode/linear-homogeneous
---
# Ecuación lineal homogénea de orden n

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Ecuación lineal homogénea de orden n.md`](<../../../diffeq/es/Conceptos/Ecuación lineal homogénea de orden n.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **EDLH-$`n`$ y el operador $`L`$ (diapositiva «§2. Ecuación lineal homogénea de orden $`n`$»)**
>
> ```math
> x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0,\qquad p_1,\dots,p_n\in C((a,b)).
> ```
> Consideremos el operador $`L:C^n((a,b))\to C((a,b))`$,
> ```math
> L(x):=x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x,\qquad x\in C^n((a,b));
> ```
> ```math
> x(t)\ \text{es solución de la EDLH-}n\ \Leftrightarrow\ L(x(t))\equiv0.
> ```
> ([L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4))

> [!WARNING]
> **⟦S-L12P05⟧ Tres abreviaturas (corrección aceptada: en las notas se usa «EDLH-$`n`$»)**
>
> Las diapositivas llaman a la misma ecuación «ОЛДУ-$`n`$», «ОДЛУ-$`n`$» ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5)) y «ЛОДУ-$`n`$» ([L14, diap. 4](../Fuentes/Texto/Lec14-es.md#s4)). Las notas usan una sola abreviatura (aquí «EDLH-$`n`$»); las citas de las diapositivas se dejan como están. ([L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4))

> [!WARNING]
> **⟦S-L12P04⟧ Cabecera de las diapositivas 4–8**
>
> El título de la subsección en la cabecera se sale del borde y solo se ve «(ОЛДУ-$`n`$)»; el título de la diapositiva 4 es «§2. Ecuación lineal homogénea de orden $`n`$». Aquí se usa ese título. ([L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4))
