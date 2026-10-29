---
id: liouville-formula
type: theorem
status: verified
tags:
- ode/liouville
---
# Fórmula de Ostrogradski–Liouville

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Fórmula de Ostrogradski–Liouville.md`](<../../../diffeq/es/Conceptos/Fórmula de Ostrogradski–Liouville.md>). Edite la fuente, no este archivo.

Objetivo de la lección 16: «Demostraremos la fórmula de Ostrogradski–Liouville». ([L16, diap. 3](../Fuentes/Texto/Lec16-es.md#s3))

<a id="thm"></a>

> **Teorema 4.5.1**
>
> ```math
> W(t)=W(t_0)e^{\int_{t_0}^{t}\mathrm{Tr}\,\mathbb{P}(\tau)d\tau},\qquad\forall t_0,t\in(a,b)
> ```
> (en la diapositiva el límite superior de la integral es $`t_1`$ ⟦T-L16P05⟧). ([L16, diap. 5](../Fuentes/Texto/Lec16-es.md#s5))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

En lo que sigue de la demostración omitiremos los argumentos. Consideremos $`\varphi_1=(\varphi_{11},\varphi_{21},\dots,\varphi_{n1})^T`$, …, $`\varphi_n=(\varphi_{1n},\varphi_{2n},\dots,\varphi_{nn})^T`$. ([L16, diap. 7](../Fuentes/Texto/Lec16-es.md#s7))

$`W(t)=\det(\varphi_1\ \dots\ \varphi_n)`$; por el [lema 4.5.1](<Lema de la derivada de un determinante.md>)
```math
\frac{dW}{dt}=\begin{vmatrix}\dot\varphi_{11}&\dots&\dot\varphi_{1n}\\ \varphi_{21}&\dots&\varphi_{2n}\\ \dots&\dots&\dots\\ \varphi_{n1}&\dots&\varphi_{nn}\end{vmatrix}+\begin{vmatrix}\varphi_{11}&\dots&\varphi_{1n}\\ \dot\varphi_{21}&\dots&\dot\varphi_{2n}\\ \dots&\dots&\dots\\ \varphi_{n1}&\dots&\varphi_{nn}\end{vmatrix}+\dots+\begin{vmatrix}\varphi_{11}&\dots&\varphi_{1n}\\ \varphi_{21}&\dots&\varphi_{2n}\\ \dots&\dots&\dots\\ \dot\varphi_{n1}&\dots&\dot\varphi_{nn}\end{vmatrix};
```
```math
\frac{d}{dt}\varphi_1=\mathbb{P}\cdot\varphi_1=\begin{pmatrix}p_{11}\varphi_{11}+p_{12}\varphi_{21}+\dots+p_{1n}\varphi_{n1}\\ p_{21}\varphi_{11}+p_{22}\varphi_{21}+\dots+p_{2n}\varphi_{n1}\\ \dots\dots\\ p_{n1}\varphi_{11}+p_{n2}\varphi_{21}+\dots+p_{nn}\varphi_{n1}\end{pmatrix}
```
(lo mismo para $`\frac{d}{dt}\varphi_2,\dots,\frac{d}{dt}\varphi_n`$). ([L16, diap. 8](../Fuentes/Texto/Lec16-es.md#s8))

En el primer determinante la primera fila es $`\dot\varphi_{1j}=p_{11}\varphi_{1j}+p_{12}\varphi_{2j}+\dots+p_{1n}\varphi_{nj}`$. Multipliquemos la 2.ª fila por $`(-p_{12})`$, …, la fila $`n`$-ésima por $`(-p_{1n})`$ ⟦T-L16P09⟧ y sumémoslas todas a la primera fila $`\Rightarrow`$ ¡el determinante no cambia! ([L16, diap. 9](../Fuentes/Texto/Lec16-es.md#s9))
```math
\Rightarrow\begin{vmatrix}p_{11}\varphi_{11}&p_{11}\varphi_{12}&\dots&p_{11}\varphi_{1n}\\ \varphi_{21}&\varphi_{22}&\dots&\varphi_{2n}\\ \vdots&&&\vdots\\ \varphi_{n1}&\varphi_{n2}&\dots&\varphi_{nn}\end{vmatrix}=p_{11}W(t).
```
Así, el primer determinante es igual a $`p_{11}W(t)`$. Con los determinantes restantes procedemos de manera análoga
```math
\Rightarrow\ \frac{dW}{dt}=p_{11}W+p_{22}W+\dots+p_{nn}W=(\mathrm{Sp}\,\mathbb{P}(t))W\ \Downarrow\ \frac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\cdot dt\ \Rightarrow\ W(t)=Ce^{\int_{t_0}^{t}\mathrm{Sp}\,\mathbb{P}(\tau)d\tau}.
```
([L16, diap. 10](../Fuentes/Texto/Lec16-es.md#s10))

Sea $`t=t_0`$ $`\Rightarrow`$ $`W(t_0)=C`$ $`\Rightarrow`$ $`W(t)=W(t_0)e^{\int_{t_0}^{t}\mathrm{Sp}\,\mathbb{P}(\tau)d\tau}`$. ∎ ([L16, diap. 11](../Fuentes/Texto/Lec16-es.md#s11))

</details>

> [!TIP]
> **Observación (pizarra)**
>
> Si $`\varphi_1,\dots,\varphi_n`$ son linealmente dependientes, entonces $`\exists\,t_0`$: $`W(t_0)=0`$ $`\Leftrightarrow`$ $`W(t)=0`$. ([L16, diap. 11](../Fuentes/Texto/Lec16-es.md#s11))

<a id="cor"></a>

> **Caso particular: la EDLH-$`n`$ (pizarras)**
>
> Para $`x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0`$, $`x=x(t)\in\mathbb{R}`$, $`p_1(t),\dots,p_n(t)\in C(a,b)`$ ([L16, diap. 11](../Fuentes/Texto/Lec16-es.md#s11)) convertimos la EDLH-$`n`$ en un sistema
> ```math
> \dot y_1=y_2,\ \dots,\ \dot y_{n-1}=y_n,\ \dot y_n=-p_1(t)y_n-\dots-p_n(t)y_1;\qquad x(t)\ \text{es solución de la EDLH-}n\ \Leftrightarrow\ (y_1,\dots,y_n)=(x,\dot x,\dots,x^{(n-1)})\ \text{es solución del sistema}.
> ```
> ([L16, diap. 12](../Fuentes/Texto/Lec16-es.md#s12)) Sean $`\varphi_1,\dots,\varphi_n`$ soluciones de la ecuación;
> $`W_{\text{ec}}(t)=\det\begin{pmatrix}\varphi_1&\dots&\varphi_n\\ \dot\varphi_1&\dots&\dot\varphi_n\\ \dots&\dots&\dots\\ \varphi_1^{(n-1)}&\dots&\varphi_n^{(n-1)}\end{pmatrix}`$; pongamos $`\tilde\varphi_i=(\varphi_i,\dot\varphi_i,\dots,\varphi_i^{(n-1)})^T`$ $`\Rightarrow`$ $`W_{\text{sis}}(t)=\det(\tilde\varphi_1\ \dots\ \tilde\varphi_n)`$. Por la fórmula de Ostrogradski–Liouville obtenemos para la EDLH-$`n`$:
> ```math
> W_{\text{ec}}(t)=W_{\text{ec}}(t_0)e^{-\int_{t_0}^{t}p_1(t)dt},
> ```
> pues ([L16, diap. 13](../Fuentes/Texto/Lec16-es.md#s13)) para $`y=(y_1,\dots,y_n)^T`$, $`\dfrac{dy}{dt}=\mathbb{P}(t)y`$, $`\mathbb{P}(t)=\begin{pmatrix}0&1&0&\dots&0\\ 0&0&1&\dots&0\\ \dots&\dots&\dots&\dots&\dots\\ 0&0&0&\dots&1\\ -p_n&-p_{n-1}&\dots&&-p_1\end{pmatrix}`$ $`\Rightarrow`$ $`\mathrm{Sp}\,\mathbb{P}(t)=-p_1`$. ([L16, diap. 14](../Fuentes/Texto/Lec16-es.md#s14))

> [!WARNING]
> **⟦T-L16P05⟧ El límite superior $`t_1`$ en la diapositiva (corrección aceptada, marcada)**
>
> En la diapositiva 5 el exponente tiene $`\int_{t_0}^{t_1}`$, aunque en el primer miembro y en el cuantificador aparece $`t`$; en la fórmula final de la pizarra el límite superior es $`t`$ ([L16, diap. 11](../Fuentes/Texto/Lec16-es.md#s11)). Arriba se escribe $`\int_{t_0}^{t}`$. ([L16, diap. 5](../Fuentes/Texto/Lec16-es.md#s5))

> [!WARNING]
> **⟦T-L16P09⟧ El factor de la fila $`n`$-ésima (corrección aceptada, marcada)**
>
> El texto de la pizarra dice «la fila $`n`$-ésima por $`(-p_n)`$», mientras que a la derecha del determinante la fila $`n`$-ésima lleva el factor $`(-p_{1n})`$ — arriba se escribe $`(-p_{1n})`$. ([L16, diap. 9](../Fuentes/Texto/Lec16-es.md#s9))

> [!IMPORTANT]
> **División entre $`W`$**
>
> El paso $`\dfrac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt`$ supone $`W\neq0`$; el caso $`W\equiv0`$ solo se menciona por separado en la observación. ([L16, diap. 10](../Fuentes/Texto/Lec16-es.md#s10))

Ejemplo: [Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)](<../Ejemplos/Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0).md>).
