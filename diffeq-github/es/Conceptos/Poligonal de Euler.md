---
id: euler-polygon
type: definition
status: verified
tags:
- ode/peano
---
# Poligonal de Euler

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Poligonal de Euler.md`](<../../../diffeq/es/Conceptos/Poligonal de Euler.md>). Edite la fuente, no este archivo.

Se construye en la demostración del [teorema de Peano](<Teorema de Peano.md>) sobre una partición $`t_0<t_1<t_2<\dots<t_k=t_0+h`$ del segmento $`[t_0,t_0+h]`$ (la figura de la pizarra es una poligonal con nodos $`t_0,t_1,t_2,\dots,t_k`$). ([L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6))

<a id="def"></a>

> **Poligonal de Euler (según la diapositiva)**
>
> ```math
> g(t)=\begin{cases}x_0+f(t_0,x_0)(t-t_0), & t\in[t_0,t_1]\\ g(t_1)+f(t_1,g(t_1))(t-t_1), & t\in[t_1,t_2]\\ \dots\dots\dots & \dots\\ g(t_m)+f(t_m,g(t_m))(t-t_m), & t\in[t_m,t_{m+1}]\end{cases}
> ```
> Convenimos en que $`g'(t_0)=f(t_0,x_0)`$, $`g'(t_k)=f(t_k,g(t_k))`$.
>
> Hemos definido la función $`g'(t)`$. Por supuesto, no será continua (tendrá saltos en los puntos $`t_0,t_1,\dots`$). ([L5, diap. 7](../Fuentes/Texto/Lec05-es.md#s7))

![Lec05_с06_ломаная_Эйлера.png](../../../diffeq/Источники/Рисунки/Lec05_с06_ломаная_Эйлера.png)
