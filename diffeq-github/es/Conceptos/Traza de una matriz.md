---
id: matrix-trace
type: definition
status: verified
tags:
- ode/liouville
---
# Traza de una matriz

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Traza de una matriz.md`](<../../../diffeq/es/Conceptos/Traza de una matriz.md>). Edite la fuente, no este archivo.

Se considera el sistema homogéneo (diapositiva «§5. Fórmula de Ostrogradski–Liouville»):
```math
\frac{dx}{dt}=\mathbb{P}(t)x,\quad x\in\mathbb{R}^n,\quad\mathbb{P}(t)=\begin{pmatrix}p_{11}(t)&\dots&p_{1n}(t)\\ \dots&\dots&\dots\\ p_{n1}(t)&\dots&p_{nn}(t)\end{pmatrix},\quad\mathbb{P}(t)\in C(a,b);
```
consideremos $`n`$ soluciones del sistema $`\varphi_1(t),\dots,\varphi_n(t)`$ y el determinante $`W(t)=\det(\varphi_1(t)\ \dots\ \varphi_n(t))`$. ([L16, diap. 4](../Fuentes/Texto/Lec16-es.md#s4))

<a id="def"></a>

> **Definición 4.5.1**
>
> Se llama **traza** de una matriz $`\mathbb{P}(t)`$ a
> ```math
> \mathrm{Sp}\,\mathbb{P}(t)=\mathrm{Tr}\,\mathbb{P}(t)=p_{11}(t)+\dots p_{nn}(t).
> ```
> ([L16, diap. 4](../Fuentes/Texto/Lec16-es.md#s4))

> [!WARNING]
> **⟦S-L16P04⟧ El capítulo en la cabecera de las diapositivas 4–7 (corrección aceptada, marcada)**
>
> En la cabecera pone «Cap. 3. ED lineales de orden superior», pero la numeración (4.5.x) y el contenido (sistemas) corresponden al capítulo 4 «Sistemas lineales de ED»; en las notas el §5 se asigna al capítulo 4. ([L16, diap. 4](../Fuentes/Texto/Lec16-es.md#s4))
