---
id: linear-ode-n-cauchy
type: definition
status: verified
tags:
- ode/linear-n
---
# Problema de Cauchy para una EDL-n

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Problema de Cauchy para una EDL-n.md`](<../../../diffeq/es/Conceptos/Problema de Cauchy para una EDL-n.md>). Edite la fuente, no este archivo.

Fijemos $`t_0\in(a,b)`$ y $`n`$ números $`x_0,x_0',\dots,x_0^{(n-1)}`$ (las palabras «$`n`$ números» están rodeadas en rojo, con «!» encima). ([L11b, diap. 7](../Fuentes/Texto/Lec11b-es.md#s7))

<a id="def"></a>

> **Definición 3.1.3**
>
> Se llama solución del problema de Cauchy para una EDL-$`n`$ con datos iniciales $`(t_0,x_0,x_0',\dots,x_0^{(n-1)})`$ a una solución $`\varphi(t)`$ tal que
> ```math
> \varphi(t_0)=x_0,\quad\varphi'(t_0)=x_0',\quad\dots,\quad\varphi^{(n-1)}(t_0)=x_0^{(n-1)}.
> ```
> ([L11b, diap. 7](../Fuentes/Texto/Lec11b-es.md#s7))

> [!WARNING]
> **⟦T-L11bP07⟧ Índice en la última condición (corrección aceptada, marcada)**
>
> En la diapositiva está impreso $`\varphi^{(n-1)}(t_0)=x_0^{(n_1)}`$; según la primera línea de la diapositiva debe ser $`x_0^{(n-1)}`$. ([L11b, diap. 7](../Fuentes/Texto/Lec11b-es.md#s7))
