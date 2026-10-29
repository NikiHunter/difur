---
id: uniform-boundedness-equicontinuity
type: definition
status: verified
tags:
- ode/peano
---
# Acotación uniforme y equicontinuidad

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Acotación uniforme y equicontinuidad.md`](<../../../diffeq/es/Conceptos/Acotación uniforme y equicontinuidad.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Definición 1.4.2**
>
> Una sucesión de funciones $`\{g_n(t)\}`$ se llama **uniformemente acotada** si $`\exists N>0`$ tal que
> ```math
> |g_n(t)|\leqslant N,\qquad\forall n\quad\forall t\in[\alpha,\beta].
> ```
> ([L5, diap. 13](../Fuentes/Texto/Lec05-es.md#s13))

<a id="def2"></a>

> **Definición 1.4.3**
>
> Una sucesión de funciones $`\{g_n(t)\}`$ se llama **equicontinua** si $`\forall\varepsilon>0`$ $`\exists\delta>0`$ tal que $`\forall n`$ $`\forall t,t'\in[\alpha,\beta]`$
> ```math
> |t-t'|<\delta\ \Rightarrow\ |g_n(t)-g_n(t')|\leqslant\varepsilon.
> ```
> ([L5, diap. 13](../Fuentes/Texto/Lec05-es.md#s13))
