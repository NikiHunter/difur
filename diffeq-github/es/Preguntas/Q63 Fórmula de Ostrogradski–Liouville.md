---
id: Q63
type: exam-question
number: 63
original: Формула Остроградского-Лиувилля.
status: draft
confidence: medium
time_to_answer: 8 min
tags:
- exam
- ode/liouville
---
# Q63. La fórmula de Ostrogradski–Liouville.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q63 Fórmula de Ostrogradski–Liouville.md`](<../../../diffeq/es/Preguntas/Q63 Fórmula de Ostrogradski–Liouville.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Para $`n`$ soluciones del sistema $`\frac{dx}{dt}=\mathbb{P}(t)x`$, $`W(t)=\det(\varphi_1\ \dots\ \varphi_n)`$ y $`\mathrm{Sp}\,\mathbb{P}=p_{11}+\dots+p_{nn}`$ ([L16, diap. 4](../Fuentes/Texto/Lec16-es.md#s4)): $`W(t)=W(t_0)e^{\int_{t_0}^t\mathrm{Tr}\,\mathbb{P}(\tau)d\tau}`$ (teorema 4.5.1; en la diapositiva el límite superior es $`t_1`$ ⟦T-L16P05⟧) ([L16, diap. 5](../Fuentes/Texto/Lec16-es.md#s5)). Por el lema 4.5.1, $`W'`$ es una suma de $`n`$ determinantes; en el $`k`$-ésimo, restando filas queda $`p_{kk}W`$, de donde $`W'=(\mathrm{Sp}\,\mathbb{P})W`$ ([L16, diap. 8](../Fuentes/Texto/Lec16-es.md#s8), [diap. 10](../Fuentes/Texto/Lec16-es.md#s10)); para una EDLH-$`n`$ $`\mathrm{Sp}\,\mathbb{P}=-p_1`$ y $`\mathcal W(t)=\mathcal W(t_0)e^{-\int_{t_0}^tp_1dt}`$ ([L16, diap. 13](../Fuentes/Texto/Lec16-es.md#s13), [diap. 14](../Fuentes/Texto/Lec16-es.md#s14)).

## Respuesta detallada

### Definiciones

> **Definición 4.5.1**
>
> Se llama **traza** de una matriz $`\mathbb{P}(t)`$ a
> ```math
> \mathrm{Sp}\,\mathbb{P}(t)=\mathrm{Tr}\,\mathbb{P}(t)=p_{11}(t)+\dots p_{nn}(t).
> ```
> ([L16, diap. 4](../Fuentes/Texto/Lec16-es.md#s4))
>
> *Bloque de: [Traza de una matriz](<../Conceptos/Traza de una matriz.md#def>)*

> **Definición 4.2.2**
>
> Sean $`x_1(t),\dots,x_n(t)`$ soluciones de un sistema lineal homogéneo en $`\mathbb{R}^n`$.
> ```math
> W(t):=\det(x_1(t),\dots,x_n(t)).
> ```
> ([L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11))
>
> *Bloque de: [Determinante de soluciones de un sistema lineal homogéneo](<../Conceptos/Determinante de soluciones de un sistema lineal homogéneo.md#def>)*

### Teorema

> **Teorema 4.5.1**
>
> ```math
> W(t)=W(t_0)e^{\int_{t_0}^{t}\mathrm{Tr}\,\mathbb{P}(\tau)d\tau},\qquad\forall t_0,t\in(a,b)
> ```
> (en la diapositiva el límite superior de la integral es $`t_1`$ ⟦T-L16P05⟧). ([L16, diap. 5](../Fuentes/Texto/Lec16-es.md#s5))
>
> *Bloque de: [Fórmula de Ostrogradski–Liouville](<../Conceptos/Fórmula de Ostrogradski–Liouville.md#thm>)*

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
>
> *Bloque de: [Fórmula de Ostrogradski–Liouville](<../Conceptos/Fórmula de Ostrogradski–Liouville.md#cor>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

En lo que sigue de la demostración omitiremos los argumentos. Consideremos $`\varphi_1=(\varphi_{11},\varphi_{21},\dots,\varphi_{n1})^T`$, …, $`\varphi_n=(\varphi_{1n},\varphi_{2n},\dots,\varphi_{nn})^T`$. ([L16, diap. 7](../Fuentes/Texto/Lec16-es.md#s7))

$`W(t)=\det(\varphi_1\ \dots\ \varphi_n)`$; por el [lema 4.5.1](<../Conceptos/Lema de la derivada de un determinante.md>)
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

*Bloque de: [Fórmula de Ostrogradski–Liouville](<../Conceptos/Fórmula de Ostrogradski–Liouville.md#proof>)*

</details>

> [!IMPORTANT]
> **División entre $`W`$**
>
> El paso $`\frac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt`$ supone $`W\neq0`$; el caso $`W\equiv0`$ solo se menciona en la observación ([L16, diap. 10](../Fuentes/Texto/Lec16-es.md#s10), [diap. 11](../Fuentes/Texto/Lec16-es.md#s11)).

## Esquema de la respuesta (qué decir, por orden)

1. El sistema, las soluciones, $`W(t)`$, la traza $`\mathrm{Sp}\,\mathbb{P}`$.
2. El enunciado del teorema 4.5.1.
3. Lema 4.5.1: $`W'`$ es una suma de $`n`$ determinantes.
4. El primer determinante: la fila $`\dot\varphi_{1j}=\sum_kp_{1k}\varphi_{kj}`$, restando filas ⇒ $`p_{11}W`$.
5. $`W'=(\mathrm{Sp}\,\mathbb{P})W`$ ⇒ la fórmula.
6. El caso particular de una EDLH-$`n`$: $`\mathrm{Sp}\,\mathbb{P}=-p_1`$.

## Qué más pueden preguntar

- El lema de la derivada de un determinante — Q62 ([L16, diap. 6](../Fuentes/Texto/Lec16-es.md#s6)).
- Observación: si las soluciones son linealmente dependientes, $`W(t_0)=0\Leftrightarrow W\equiv0`$ ([L16, diap. 11](../Fuentes/Texto/Lec16-es.md#s11)).

## Errores típicos

- El factor de la fila $`n`$-ésima es $`(-p_{1n})`$; en la pizarra hay un lapsus: $`(-p_n)`$ ⟦T-L16P09⟧ ([L16, diap. 9](../Fuentes/Texto/Lec16-es.md#s9)).
- La cabecera de las diapositivas del §5 dice «Cap. 3», aunque es el capítulo 4, sobre sistemas ⟦S-L16P04⟧ ([L16, diap. 4](../Fuentes/Texto/Lec16-es.md#s4)).

## Preguntas relacionadas

- [Q62 Lema de la derivada de un determinante](<Q62 Lema de la derivada de un determinante.md>) — Lema de la derivada de un determinante.
- [Q58 Teorema de las propiedades de la matriz fundamental](<Q58 Teorema de las propiedades de la matriz fundamental.md>) — Teorema de las propiedades de la matriz fundamental.
- [Q42 Wronskiano](<Q42 Wronskiano.md>) — El determinante de Wronski.

## Tarjetas

#flashcards/ode

- **¿La fórmula de Ostrogradski–Liouville?** — $`W(t)=W(t_0)e^{\int_{t_0}^t\mathrm{Sp}\,\mathbb{P}(\tau)d\tau}`$ ([L16, diap. 11](../Fuentes/Texto/Lec16-es.md#s11))
- **¿Fórmula de Liouville para una EDLH-$`n`$?** — $`\mathcal W(t)=\mathcal W(t_0)e^{-\int_{t_0}^tp_1dt}`$, pues $`\mathrm{Sp}\,\mathbb{P}=-p_1`$ ([L16, diap. 13](../Fuentes/Texto/Lec16-es.md#s13), [diap. 14](../Fuentes/Texto/Lec16-es.md#s14))

## Fuentes

- [L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11) · [transcripción Lec15, diapositiva 11](../Fuentes/Texto/Lec15-es.md#s11)
- [L16, diap. 4](../Fuentes/Texto/Lec16-es.md#s4) · [transcripción Lec16, diapositiva 4](../Fuentes/Texto/Lec16-es.md#s4)
- [L16, diap. 5](../Fuentes/Texto/Lec16-es.md#s5) · [transcripción Lec16, diapositiva 5](../Fuentes/Texto/Lec16-es.md#s5)
- [L16, diap. 6](../Fuentes/Texto/Lec16-es.md#s6) · [transcripción Lec16, diapositiva 6](../Fuentes/Texto/Lec16-es.md#s6)
- [L16, diap. 7](../Fuentes/Texto/Lec16-es.md#s7) · [transcripción Lec16, diapositiva 7](../Fuentes/Texto/Lec16-es.md#s7)
- [L16, diap. 8](../Fuentes/Texto/Lec16-es.md#s8) · [transcripción Lec16, diapositiva 8](../Fuentes/Texto/Lec16-es.md#s8)
- [L16, diap. 9](../Fuentes/Texto/Lec16-es.md#s9) · [transcripción Lec16, diapositiva 9](../Fuentes/Texto/Lec16-es.md#s9)
- [L16, diap. 10](../Fuentes/Texto/Lec16-es.md#s10) · [transcripción Lec16, diapositiva 10](../Fuentes/Texto/Lec16-es.md#s10)
- [L16, diap. 11](../Fuentes/Texto/Lec16-es.md#s11) · [transcripción Lec16, diapositiva 11](../Fuentes/Texto/Lec16-es.md#s11)
- [L16, diap. 12](../Fuentes/Texto/Lec16-es.md#s12) · [transcripción Lec16, diapositiva 12](../Fuentes/Texto/Lec16-es.md#s12)
- [L16, diap. 13](../Fuentes/Texto/Lec16-es.md#s13) · [transcripción Lec16, diapositiva 13](../Fuentes/Texto/Lec16-es.md#s13)
- [L16, diap. 14](../Fuentes/Texto/Lec16-es.md#s14) · [transcripción Lec16, diapositiva 14](../Fuentes/Texto/Lec16-es.md#s14)

Notas: [Traza de una matriz](<../Conceptos/Traza de una matriz.md>), [Determinante de soluciones de un sistema lineal homogéneo](<../Conceptos/Determinante de soluciones de un sistema lineal homogéneo.md>), [Fórmula de Ostrogradski–Liouville](<../Conceptos/Fórmula de Ostrogradski–Liouville.md>)
