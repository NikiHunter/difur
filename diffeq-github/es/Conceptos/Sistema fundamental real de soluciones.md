---
id: real-fundamental-system
type: lemma
status: verified
tags:
- ode/constant-coefficients
---
# Sistema fundamental real de soluciones

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Sistema fundamental real de soluciones.md`](<../../../diffeq/es/Conceptos/Sistema fundamental real de soluciones.md>). Edite la fuente, no este archivo.

Observación (manuscrita sobre el lema): las raíces de $`p_n(\lambda)`$ pueden ser complejas $`\Rightarrow`$ $`\lambda\in\mathbb{C}`$ $`\Rightarrow`$ los enunciados de los lemas 3.3.1–3.3.3 siguen siendo válidos. ([L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12))

<a id="thm"></a>

> **Lema 3.3.4**
>
> Sean $`y_1,\dots,y_n`$ un sistema fundamental de soluciones de la EDLH-$`n`$. Supongamos además que $`y_1=\overline{y}_2`$. Pongamos
> ```math
> \psi_1=\frac{y_1+y_2}{2},\qquad\psi_2=\frac{y_1-y_2}{2i}.
> ```
> Entonces $`\psi_1,\psi_2,y_3,\dots,y_n`$ también es un sistema fundamental de soluciones.
>
> Anotación manuscrita: $`y_1(t)=a(t)+ib(t)`$, $`y_2(t)=a(t)-ib(t)`$ $`\Rightarrow`$ $`y_1=\overline{y_2}`$. ([L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

**①** $`\psi_1,\psi_2`$ son soluciones de la EDLH-$`n`$, pues son combinaciones lineales de soluciones.

**②** Consideremos los wronskianos
```math
\Phi=\begin{pmatrix}y_1&y_2&\dots&y_n\\ y_1'&y_2'&\dots&y_n'\\ \dots&\dots&\dots&\dots\\ y_1^{(n-1)}&y_2^{(n-1)}&\dots&y_n^{(n-1)}\end{pmatrix},\qquad
\Psi=\begin{pmatrix}\psi_1&\psi_2&y_3&\dots&y_n\\ \psi_1'&\psi_2'&y_3'&\dots&y_n'\\ \dots&\dots&\dots&\dots&\dots\\ \psi_1^{(n-1)}&\psi_2^{(n-1)}&y_3^{(n-1)}&\dots&y_n^{(n-1)}\end{pmatrix}.
```
$`y_1,\dots,y_n`$ es un SFS $`\Rightarrow`$ $`\det\Phi\neq0`$. Mostremos que $`\det\Psi\neq0`$. Introducimos la matriz
```math
K=\begin{pmatrix}\frac12&\frac1{2i}&\\ \frac12&-\frac1{2i}&\mathbb{O}\\ \mathbb{O}&&\begin{matrix}1&&\mathbb{O}\\ &\ddots&\\ \mathbb{O}&&1\end{matrix}\end{pmatrix}_{n\times n}
```
([L13, diap. 13](../Fuentes/Texto/Lec13-es.md#s13))
```math
\det K=\det\begin{pmatrix}\frac12&\frac1{2i}\\ \frac12&-\frac1{2i}\end{pmatrix}\cdot1=-\frac1{4i}-\frac1{4i}=-\frac1{2i}\neq0,\qquad
\det\Psi=\underbrace{\det\Phi}_{\neq0}\cdot\underbrace{\det K}_{\neq0}\neq0.
```
Es decir, $`\psi_1,\psi_2,y_3,\dots,y_n`$ son soluciones de la EDLH-$`n`$ y su wronskiano $`\neq0`$ $`\Rightarrow`$ $`\psi_1,\psi_2,y_3,\dots,y_n`$ son linealmente independientes $`\Rightarrow`$ forman un SFS. ∎ ([L13, diap. 14](../Fuentes/Texto/Lec13-es.md#s14))

</details>

> [!TIP]
> **Lo que la pizarra no escribe**
>
> La igualdad $`\Psi=\Phi K`$ no se escribe explícitamente en la pizarra; solo se usa $`\det\Psi=\det\Phi\cdot\det K`$. ([L13, diap. 14](../Fuentes/Texto/Lec13-es.md#s14))

<a id="example"></a>

> **Un par de raíces complejas (pizarra)**
>
> ```math
> \lambda_1=\alpha+i\beta:\ e^{\lambda_1t}=e^{(\alpha+i\beta)t}=e^{\alpha t}(\cos\beta t+i\sin\beta t);\qquad
> \lambda_2=\alpha-i\beta:\ e^{\lambda_2t}=e^{(\alpha-i\beta)t}=e^{\alpha t}(\cos\beta t-i\sin\beta t);
> ```
> ```math
> \left.\begin{array}{l}y_1=e^{\alpha t}\cos\beta t+ie^{\alpha t}\sin\beta t\\ y_2=e^{\alpha t}\cos\beta t-ie^{\alpha t}\sin\beta t\end{array}\right\}\Rightarrow\
> \psi_1=\frac{y_1+y_2}{2}=e^{\alpha t}\cos\beta t,\qquad\psi_2=\frac{y_1-y_2}{2i}=e^{\alpha t}\sin\beta t.
> ```
> ([L13, diap. 17](../Fuentes/Texto/Lec13-es.md#s17))
