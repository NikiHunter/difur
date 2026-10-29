---
title: Lección 16
type: transcripción-fuente
lecture: 16
date: 2025-12-18
tags:
- diffeq
- lección
- fuente
- parte-2
---
# Lección 16 — Fórmula de Ostrogradski–Liouville, lema de derivación de un determinante, ejemplo de resolución de un sistema no homogéneo

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec16-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec16-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec16.pdf` (nombre original `ode25_26_lecture_16_notes.pdf`), **17 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> 7 diapositivas impresas (contador `k / 7`), 10 pizarras manuscritas (páginas 7–16).
> Fecha en la portada: 18 de diciembre de 2025. La cabecera de las diapositivas 4–7 dice «Cap. 3. ED lineales de orden superior», mientras que los enunciados se numeran 4.5.x (capítulo 4) — ⟦S-L16P04⟧. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa (portada), 1 / 7.*

Ecuaciones diferenciales. Lección 16. 18 de diciembre de 2025. © D. E. Apushkinskaya (RUDN).

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 2 / 7.*

Queda una lección

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 3 / 7.*

- Demostraremos la fórmula de Ostrogradski–Liouville.

---

<a id="s4"></a>

## Diapositiva 4 — §5. Fórmula de Ostrogradski–Liouville

*PDF: página 4 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3. ED lineales de orden superior (así en la cabecera) / §5. Fórmula de Ostrogradski–Liouville. Tipo de página: diapositiva impresa, 4 / 7.*

```math
\frac{dx}{dt} = \mathbb{P}(t)x, \quad x \in \mathbb{R}^n, \quad \mathbb{P}(t) = \begin{pmatrix} p_{11}(t) & \dots & p_{1n}(t)\\ \dots & \dots & \dots\\ p_{n1}(t) & \dots & p_{nn}(t) \end{pmatrix},
```

```math
\mathbb{P}(t) \in C(a, b)
```

Consideremos $`n`$ soluciones del sistema $`\varphi_1(t), \dots, \varphi_n(t)`$ y el determinante

```math
W(t) = \det(\varphi_1(t) \dots \varphi_n(t))
```

**Definición 4.5.1** Se llama *traza* de una matriz $`\mathbb{P}(t)`$ a

```math
\operatorname{Sp}\mathbb{P}(t) = \operatorname{Tr}\mathbb{P}(t) = p_{11}(t) + \dots p_{nn}(t)
```

---

<a id="s5"></a>

## Diapositiva 5 — Teorema 4.5.1

*PDF: página 5 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3 (así en la cabecera) / §5. Tipo de página: diapositiva impresa, 5 / 7.*

**Teorema 4.5.1**

```math
W(t) = W(t_0)\,e^{\int_{t_0}^{t_1}\operatorname{Tr}\mathbb{P}(\tau)d\tau}, \qquad \forall t_0, t \in (a, b)
```

> [!WARNING]
> **⟦T-L16P05⟧ El límite superior de la integral del exponente está impreso como $`t_1`$, aunque en el primer miembro y en el cuantificador aparece $`t`$; en la fórmula final de la pizarra ([diapositiva 11](#s11)) el límite superior es $`t`$. Se transcribe como en la diapositiva.**
>

---

<a id="s6"></a>

## Diapositiva 6 — Observación y lema 4.5.1

*PDF: página 6 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3 (así en la cabecera) / §5. Tipo de página: diapositiva impresa, 6 / 7.*

**Observación** Consideremos el determinante

```math
\Delta(t) = \begin{vmatrix} a_{11}(t) & \dots & a_{1n}(t)\\ \dots & \dots & \dots\\ a_{n1}(t) & \dots & a_{nn}(t) \end{vmatrix}
```

**Lema 4.5.1**

```math
\frac{d}{dt}\Delta(t) = \begin{vmatrix} \dot a_{11}(t) & \dots & \dot a_{1n}(t)\\ \dots & \dots & \dots\\ a_{n1}(t) & \dots & a_{nn}(t) \end{vmatrix} + \dots + \begin{vmatrix} a_{11}(t) & \dots & a_{1n}(t)\\ \dots & \dots & \dots\\ \dot a_{n1}(t) & \dots & \dot a_{nn}(t) \end{vmatrix}
```

---

<a id="s7"></a>

## Diapositiva 7 — Demostración del lema 4.5.1; comienzo de la demostración del teorema 4.5.1

*PDF: página 7 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (del lema 4.5.1)

```math
\Delta(t) = \sum_{i_1\dots i_n} (-1)^{\sigma(i_1\dots i_n)}\, a_{1i_1}a_{2i_2}\dots a_{ni_n},
```

aquí $`\sigma`$ es la paridad de la permutación

Entonces

```math
\dot\Delta(t) = \sum_{i_1\dots i_n} (-1)^{\sigma(i_1\dots i_n)}\bigl[\dot a_{1i_1}a_{2i_2}\dots a_{ni_n} +
```

```math
+ a_{1i_1}\dot a_{2i_2}\dots a_{ni_n} + \dots + a_{1i_1}a_{2i_2}\dots\dot a_{ni_n}\bigr] \qquad ∎
```

Demostración (del teorema 4.5.1)

En lo que sigue de la demostración omitiremos los argumentos

Consideremos $`\varphi_1 = \begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix}, \dots, \varphi_n = \begin{pmatrix}\varphi_{1n}\\ \varphi_{2n}\\ \vdots\\ \varphi_{nn}\end{pmatrix} \Rightarrow`$

---

<a id="s8"></a>

## Diapositiva 8 — Demostración del teorema 4.5.1: la derivada de W

*PDF: página 8 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
W(t) = \det(\varphi_1 \dots \varphi_n)
```

```math
\frac{dW}{dt} \underset{\text{lema 4.5.1}}{=} \begin{vmatrix} \dot\varphi_{11} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \dots & \varphi_{2n}\\ \dots & \dots & \dots\\ \varphi_{n1} & \dots & \varphi_{nn} \end{vmatrix} + \begin{vmatrix} \varphi_{11} & \dots & \varphi_{1n}\\ \dot\varphi_{21} & \dots & \dot\varphi_{2n}\\ \dots & \dots & \dots\\ \varphi_{n1} & \dots & \varphi_{nn} \end{vmatrix} + \dots + \begin{vmatrix} \varphi_{11} & \dots & \varphi_{1n}\\ \varphi_{21} & \dots & \varphi_{2n}\\ \dots & \dots & \dots\\ \dot\varphi_{n1} & \dots & \dot\varphi_{nn} \end{vmatrix}
```

```math
\underbrace{\frac{d}{dt}\varphi_1}_{\shortparallel\ \mathbb{P}\cdot\varphi_1} = \frac{d}{dt}\begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix}
```

```math
\mathbb{P}\cdot\varphi_1 = \begin{pmatrix} p_{11} & \dots & p_{1n}\\ p_{21} & \dots & p_{2n}\\ \dots & \dots & \dots\\ p_{n1} & \dots & p_{nn} \end{pmatrix}\begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix} = \begin{pmatrix} p_{11}\varphi_{11} + p_{12}\varphi_{21} + \dots + p_{1n}\varphi_{n1}\\ p_{21}\varphi_{11} + p_{22}\varphi_{21} + \dots + p_{2n}\varphi_{n1}\\ \dots\dots\dots\dots\\ p_{n1}\varphi_{11} + p_{n2}\varphi_{21} + \dots + p_{nn}\varphi_{n1} \end{pmatrix}
```

(la primera fila del resultado está resaltada en verde; abajo, en verde: $`\frac{d}{dt}\varphi_2`$, $`\frac{d}{dt}\varphi_3`$, …, $`\frac{d}{dt}\varphi_n`$)

---

<a id="s9"></a>

## Diapositiva 9 — Demostración del teorema 4.5.1: transformación del primer determinante

*PDF: página 9 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
\begin{vmatrix} \dot\varphi_{11} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = \begin{vmatrix} p_{11}\varphi_{11} + p_{12}\varphi_{21} + \dots + p_{1n}\varphi_{n1} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} \begin{matrix} \\ \cdot(-p_{12})\\ \dots\\ \cdot(-p_{1n}) \end{matrix}
```

(con flechas: $`\dot\varphi_{12} = p_{11}\varphi_{12} + p_{12}\varphi_{22} + \dots + p_{1n}\varphi_{n2}`$; $`\dot\varphi_{1n} = p_{11}\varphi_{1n} + p_{12}\varphi_{2n} + \dots + p_{1n}\varphi_{nn}`$)

Multipliquemos la 2.ª fila por $`(-p_{12})`$, …, la fila $`n`$-ésima por $`(-p_n)`$ y sumémoslas todas a la primera fila

$`\Rightarrow`$ ¡el determinante no cambia!

$`\Rightarrow`$

> [!WARNING]
> **⟦T-L16P09⟧ El texto dice «la fila $`n`$-ésima por $`(-p_n)`$», mientras que a la derecha del determinante la fila $`n`$-ésima lleva el factor $`(-p_{1n})`$. Por el sentido es $`(-p_{1n})`$. Se transcribe como en la pizarra.**
>

---

<a id="s10"></a>

## Diapositiva 10 — Demostración del teorema 4.5.1: dW/dt = Sp P · W

*PDF: página 10 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
\Rightarrow \begin{vmatrix} p_{11}\varphi_{11} & p_{11}\varphi_{12} & \dots & p_{11}\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \vdots & & & \vdots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = p_{11}W(t)
```

Así pues, hemos obtenido que

```math
\begin{vmatrix} \dot\varphi_{11} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = p_{11}W(t)
```

Con los determinantes restantes procedemos de manera análoga

```math
\Rightarrow \frac{dW}{dt} = p_{11}W + p_{22}W + \dots + p_{nn}W = (\operatorname{Sp}\mathbb{P}(t))\,W
```

```math
\Downarrow
```

```math
\frac{dW}{W} = \operatorname{Sp}\mathbb{P}\cdot dt \Rightarrow W(t) = C\,e^{\int_{t_0}^{t}\operatorname{Sp}\mathbb{P}(\tau)d\tau}
```

---

<a id="s11"></a>

## Diapositiva 11 — Final de la demostración; observaciones

*PDF: página 11 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Sea $`t = t_0 \Rightarrow W(t_0) = C \Rightarrow`$

```math
\Rightarrow W(t) = W(t_0)\,e^{\int_{t_0}^{t}\operatorname{Sp}\mathbb{P}(\tau)d\tau}
```

**Observación** Si $`\varphi_1, \dots, \varphi_n`$ son linealmente dependientes, entonces

```math
\exists\, t_0 :\ W(t_0) = 0 \;\Leftrightarrow\; W(t) = 0
```

**Observación** Consideremos un caso particular de la fórmula de Ostrogradski–Liouville (es decir, consideremos la EDLH-$`n`$)

```math
x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0, \qquad x = x(t) \in \mathbb{R},
```

> [!NOTE]
> **El paso $`\dfrac{dW}{W} = \operatorname{Sp}\mathbb{P}\,dt`$ de la [diapositiva 10](#s10) supone dividir entre $`W`$; el caso $`W \equiv 0`$ solo se trata por separado en la observación anterior.**
>

---

<a id="s12"></a>

## Diapositiva 12 — Caso particular de la EDLH-n: reducción a un sistema

*PDF: página 12 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

$`p_1(t), \dots, p_n(t) \in C(a,b)`$

Convertimos la EDLH-$`n`$ en un sistema

```math
\begin{cases}
\dot y_1 = y_2\\
\dot y_2 = y_3\\
\quad\vdots\\
\dot y_{n-1} = y_n\\
\dot y_n = -p_1(t)y_n - \dots - p_n(t)y_1
\end{cases}
```

```math
x(t) - \text{solución de la EDLH-}n \;\Leftrightarrow\; \left.\begin{array}{l} y_1(t) = x(t)\\ y_2(t) = \dot x(t)\\ \quad\vdots\\ y_n(t) = x^{(n-1)}(t) \end{array}\right\} - \text{solución del sistema}
```

Sean $`\varphi_1(t), \dots, \varphi_n(t)`$ soluciones de la ecuación

---

<a id="s13"></a>

## Diapositiva 13 — Caso particular de la EDLH-n: fórmula de Liouville

*PDF: página 13 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
W_{\text{ec}}(t) = \det\begin{pmatrix} \varphi_1 & \varphi_2 & \dots & \varphi_n\\ \dot\varphi_1 & \dot\varphi_2 & \dots & \dot\varphi_n\\ \dots & \dots & \dots & \dots\\ \varphi_1^{(n-1)} & \varphi_2^{(n-1)} & \dots & \varphi_n^{(n-1)} \end{pmatrix}
```

Pongamos $`\tilde\varphi_i = \begin{pmatrix}\varphi_i\\ \dot\varphi_i\\ \vdots\\ \varphi_i^{(n-1)}\end{pmatrix} \Rightarrow W_{\text{sis}}(t) = \det(\tilde\varphi_1 \dots \tilde\varphi_n)`$

Por la fórmula de Ostrogradski–Liouville obtenemos para la EDLH-$`n`$ que

```math
W_{\text{ec}}(t) = W_{\text{ec}}(t_0)\,e^{-\int_{t_0}^{t}p_1(t)dt}, \quad \text{pues}
```

$`\Rightarrow`$

---

<a id="s14"></a>

## Diapositiva 14 — Caso particular (final); ejemplo: un sistema con matriz constante

*PDF: página 14 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
y = \begin{pmatrix}y_1\\ y_2\\ \vdots\\ y_n\end{pmatrix} \qquad \frac{dy}{dt} = \mathbb{P}(t)y, \text{ donde } \mathbb{P}(t) = \begin{pmatrix} 0 & 1 & 0 & \dots & 0\\ 0 & 0 & 1 & \dots & 0\\ \dots & \dots & \dots & \dots & \dots\\ 0 & 0 & 0 & \dots & 1\\ -p_n & -p_{n-1} & \dots & & -p_1 \end{pmatrix}
```

```math
\Rightarrow \operatorname{Sp}\mathbb{P}(t) = -p_1
```

**Ejemplo**

```math
\begin{cases} \dot y_1 = y_1 + 2y_2 + e^t\\ \dot y_2 = 2y_1 + y_2 \end{cases}
\qquad \mathbb{P}(t) = \mathbb{A} = \begin{pmatrix}1 & 2\\ 2 & 1\end{pmatrix}, \quad \mathbb{Q}(t) = \begin{pmatrix}e^t\\ 0\end{pmatrix}
```

```math
\det(\mathbb{A} - \lambda E) = 0 \qquad \begin{vmatrix} 1-\lambda & 2\\ 2 & 1-\lambda \end{vmatrix} = (1-\lambda)^2 - 4 = 0
```

```math
(1-\lambda)^2 = 4 \to 1-\lambda = \pm 2 \Rightarrow \lambda_1 = 3, \quad \lambda_2 = -1
```

---

<a id="s15"></a>

## Diapositiva 15 — Ejemplo: vectores propios, Φ y Φ⁻¹

*PDF: página 15 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
(\mathbb{A} - \lambda E)\begin{pmatrix}y_1\\ y_2\end{pmatrix} = 0
```

$`\boxed{\lambda = 3}`$ $`\quad \begin{pmatrix}-2 & 2\\ 2 & -2\end{pmatrix}\begin{pmatrix}y_1\\ y_2\end{pmatrix} = \begin{pmatrix}0\\ 0\end{pmatrix}`$ $`\quad y_1 = y_2 \Rightarrow \gamma_1 = \begin{pmatrix}1\\ 1\end{pmatrix}`$

$`\boxed{\lambda = -1}`$ $`\quad \begin{pmatrix}2 & 2\\ 2 & 2\end{pmatrix}\begin{pmatrix}y_1\\ y_2\end{pmatrix} = \begin{pmatrix}0\\ 0\end{pmatrix}`$ $`\quad y_1 = -y_2 \Rightarrow \gamma_2 = \begin{pmatrix}-1\\ 1\end{pmatrix}`$

```math
\Phi(t) = \left(\gamma_1e^{3t}\ \ \gamma_2e^{-t}\right) = \begin{pmatrix} e^{3t} & -e^{-t}\\ e^{3t} & e^{-t} \end{pmatrix}
```

```math
\Phi^{-1}(t) = \frac12\begin{pmatrix} e^{-3t} & e^{-3t}\\ -e^{t} & e^{t} \end{pmatrix}
```

```math
\varphi = \Phi\cdot\int\Phi^{-1}\cdot\mathbb{Q}\,dt \Rightarrow
```

---

<a id="s16"></a>

## Diapositiva 16 — Ejemplo: solución particular y solución general

*PDF: página 16 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
\Phi^{-1}\cdot\mathbb{Q} = \frac12\begin{pmatrix} e^{-3t} & e^{-3t}\\ -e^{t} & e^{t} \end{pmatrix}\cdot\begin{pmatrix}e^t\\ 0\end{pmatrix} = \frac12\begin{pmatrix} e^{-2t}\\ -e^{2t} \end{pmatrix}
```

```math
\int\Phi^{-1}\mathbb{Q}\,dt = \frac12\begin{pmatrix} \int e^{-2t}dt\\ -\int e^{2t}dt \end{pmatrix} = -\frac14\begin{pmatrix} e^{-2t}\\ e^{2t} \end{pmatrix}
```

```math
\Rightarrow \varphi(t) = \Phi\cdot\left(-\frac14\right)\begin{pmatrix}e^{-2t}\\ e^{2t}\end{pmatrix} = \left(-\frac14\right)\begin{pmatrix} e^{3t} & -e^{-t}\\ e^{3t} & e^{-t} \end{pmatrix}\begin{pmatrix}e^{-2t}\\ e^{2t}\end{pmatrix} =
```

```math
= \left(-\frac14\right)\begin{pmatrix} e^t - e^t\\ e^t + e^t \end{pmatrix} = -\frac14\begin{pmatrix}0\\ 2e^t\end{pmatrix} = -\frac12\begin{pmatrix}0\\ e^t\end{pmatrix}
```

```math
y(t) = \Phi\cdot C + \varphi(t) = c_1\begin{pmatrix}e^{3t}\\ e^{3t}\end{pmatrix} + c_2\begin{pmatrix}-e^{-t}\\ e^{-t}\end{pmatrix} - \frac12\begin{pmatrix}0\\ e^t\end{pmatrix}
```

---

<a id="s17"></a>

## Diapositiva 17 — The last but not least

*PDF: página 17 de `Lec16.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3 (así en la cabecera) / §5. Tipo de página: diapositiva impresa, 7 / 7 (diapositiva humorística).*

```math
y = \frac{\ln\left(\frac{x}{m} - sa\right)}{r^2}
```

```math
yr^2 = \ln\left(\frac{x}{m} - sa\right)
```

```math
e^{yr^2} = \frac{x}{m} - sa
```

```math
me^{yr^2} = x - sam
```

```math
\boxed{me^{rry} = x - mas}
```
