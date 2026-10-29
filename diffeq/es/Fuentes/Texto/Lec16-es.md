---
title: "Lección 16"
lecture: 16
date: 2025-12-18
source: "[[Lec16.pdf]]"
pdf_pages: 17
printed_slides: 7
type: transcripción-fuente
stage: 1
tags: [diffeq, lección, fuente, parte-2]
---

# Lección 16 — Fórmula de Ostrogradski–Liouville, lema de derivación de un determinante, ejemplo de resolución de un sistema no homogéneo

> [!info] Fuente y numeración
> Archivo `Источники/PDF/Lec16.pdf` (nombre original `ode25_26_lecture_16_notes.pdf`), **17 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> 7 diapositivas impresas (contador `k / 7`), 10 pizarras manuscritas (páginas 7–16).
> Fecha en la portada: 18 de diciembre de 2025. La cabecera de las diapositivas 4–7 dice «Cap. 3. ED lineales de orden superior», mientras que los enunciados se numeran 4.5.x (capítulo 4) — ⟦S-L16P04⟧. Véase también [[Manifiesto de fuentes|MANIFEST]] y [[Registro de incidencias]].

---

## Diapositiva 1 — Ecuaciones diferenciales ^s1

![[Lec16.pdf#page=1&height=400]]

*Tipo de página: diapositiva impresa (portada), 1 / 7.*

Ecuaciones diferenciales. Lección 16. 18 de diciembre de 2025. © D. E. Apushkinskaya (RUDN).

---

## Diapositiva 2 — Cita del día: ^s2

![[Lec16.pdf#page=2&height=400]]

*Tipo de página: diapositiva impresa, 2 / 7.*

Queda una lección

---

## Diapositiva 3 — Objetivo de la lección: ^s3

![[Lec16.pdf#page=3&height=400]]

*Tipo de página: diapositiva impresa, 3 / 7.*

- Demostraremos la fórmula de Ostrogradski–Liouville.

---

## Diapositiva 4 — §5. Fórmula de Ostrogradski–Liouville ^s4

![[Lec16.pdf#page=4&height=400]]

*Sección: Cap. 3. ED lineales de orden superior (así en la cabecera) / §5. Fórmula de Ostrogradski–Liouville. Tipo de página: diapositiva impresa, 4 / 7.*

$$
\frac{dx}{dt} = \mathbb{P}(t)x, \quad x \in \mathbb{R}^n, \quad \mathbb{P}(t) = \begin{pmatrix} p_{11}(t) & \dots & p_{1n}(t)\\ \dots & \dots & \dots\\ p_{n1}(t) & \dots & p_{nn}(t) \end{pmatrix},
$$

$$
\mathbb{P}(t) \in C(a, b)
$$

Consideremos $n$ soluciones del sistema $\varphi_1(t), \dots, \varphi_n(t)$ y el determinante

$$
W(t) = \det(\varphi_1(t) \dots \varphi_n(t))
$$

**Definición 4.5.1** Se llama *traza* de una matriz $\mathbb{P}(t)$ a

$$
\operatorname{Sp}\mathbb{P}(t) = \operatorname{Tr}\mathbb{P}(t) = p_{11}(t) + \dots p_{nn}(t)
$$

---

## Diapositiva 5 — Teorema 4.5.1 ^s5

![[Lec16.pdf#page=5&height=400]]

*Sección: Cap. 3 (así en la cabecera) / §5. Tipo de página: diapositiva impresa, 5 / 7.*

**Teorema 4.5.1**

$$
W(t) = W(t_0)\,e^{\int_{t_0}^{t_1}\operatorname{Tr}\mathbb{P}(\tau)d\tau}, \qquad \forall t_0, t \in (a, b)
$$

> [!warning] ⟦T-L16P05⟧ El límite superior de la integral del exponente está impreso como $t_1$, aunque en el primer miembro y en el cuantificador aparece $t$; en la fórmula final de la pizarra ([[Lec16-es#^s11|diapositiva 11]]) el límite superior es $t$. Se transcribe como en la diapositiva.

---

## Diapositiva 6 — Observación y lema 4.5.1 ^s6

![[Lec16.pdf#page=6&height=400]]

*Sección: Cap. 3 (así en la cabecera) / §5. Tipo de página: diapositiva impresa, 6 / 7.*

**Observación** Consideremos el determinante

$$
\Delta(t) = \begin{vmatrix} a_{11}(t) & \dots & a_{1n}(t)\\ \dots & \dots & \dots\\ a_{n1}(t) & \dots & a_{nn}(t) \end{vmatrix}
$$

**Lema 4.5.1**

$$
\frac{d}{dt}\Delta(t) = \begin{vmatrix} \dot a_{11}(t) & \dots & \dot a_{1n}(t)\\ \dots & \dots & \dots\\ a_{n1}(t) & \dots & a_{nn}(t) \end{vmatrix} + \dots + \begin{vmatrix} a_{11}(t) & \dots & a_{1n}(t)\\ \dots & \dots & \dots\\ \dot a_{n1}(t) & \dots & \dot a_{nn}(t) \end{vmatrix}
$$

---

## Diapositiva 7 — Demostración del lema 4.5.1; comienzo de la demostración del teorema 4.5.1 ^s7

![[Lec16.pdf#page=7&height=400]]

*Tipo de página: pizarra manuscrita.*

Demostración (del lema 4.5.1)

$$
\Delta(t) = \sum_{i_1\dots i_n} (-1)^{\sigma(i_1\dots i_n)}\, a_{1i_1}a_{2i_2}\dots a_{ni_n},
$$

aquí $\sigma$ es la paridad de la permutación

Entonces

$$
\dot\Delta(t) = \sum_{i_1\dots i_n} (-1)^{\sigma(i_1\dots i_n)}\bigl[\dot a_{1i_1}a_{2i_2}\dots a_{ni_n} +
$$

$$
+ a_{1i_1}\dot a_{2i_2}\dots a_{ni_n} + \dots + a_{1i_1}a_{2i_2}\dots\dot a_{ni_n}\bigr] \qquad ∎
$$

Demostración (del teorema 4.5.1)

En lo que sigue de la demostración omitiremos los argumentos

Consideremos $\varphi_1 = \begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix}, \dots, \varphi_n = \begin{pmatrix}\varphi_{1n}\\ \varphi_{2n}\\ \vdots\\ \varphi_{nn}\end{pmatrix} \Rightarrow$

---

## Diapositiva 8 — Demostración del teorema 4.5.1: la derivada de W ^s8

![[Lec16.pdf#page=8&height=400]]

*Tipo de página: pizarra manuscrita.*

$$
W(t) = \det(\varphi_1 \dots \varphi_n)
$$

$$
\frac{dW}{dt} \underset{\text{lema 4.5.1}}{=} \begin{vmatrix} \dot\varphi_{11} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \dots & \varphi_{2n}\\ \dots & \dots & \dots\\ \varphi_{n1} & \dots & \varphi_{nn} \end{vmatrix} + \begin{vmatrix} \varphi_{11} & \dots & \varphi_{1n}\\ \dot\varphi_{21} & \dots & \dot\varphi_{2n}\\ \dots & \dots & \dots\\ \varphi_{n1} & \dots & \varphi_{nn} \end{vmatrix} + \dots + \begin{vmatrix} \varphi_{11} & \dots & \varphi_{1n}\\ \varphi_{21} & \dots & \varphi_{2n}\\ \dots & \dots & \dots\\ \dot\varphi_{n1} & \dots & \dot\varphi_{nn} \end{vmatrix}
$$

$$
\underbrace{\frac{d}{dt}\varphi_1}_{\shortparallel\ \mathbb{P}\cdot\varphi_1} = \frac{d}{dt}\begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix}
$$

$$
\mathbb{P}\cdot\varphi_1 = \begin{pmatrix} p_{11} & \dots & p_{1n}\\ p_{21} & \dots & p_{2n}\\ \dots & \dots & \dots\\ p_{n1} & \dots & p_{nn} \end{pmatrix}\begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix} = \begin{pmatrix} p_{11}\varphi_{11} + p_{12}\varphi_{21} + \dots + p_{1n}\varphi_{n1}\\ p_{21}\varphi_{11} + p_{22}\varphi_{21} + \dots + p_{2n}\varphi_{n1}\\ \dots\dots\dots\dots\\ p_{n1}\varphi_{11} + p_{n2}\varphi_{21} + \dots + p_{nn}\varphi_{n1} \end{pmatrix}
$$

(la primera fila del resultado está resaltada en verde; abajo, en verde: $\frac{d}{dt}\varphi_2$, $\frac{d}{dt}\varphi_3$, …, $\frac{d}{dt}\varphi_n$)

---

## Diapositiva 9 — Demostración del teorema 4.5.1: transformación del primer determinante ^s9

![[Lec16.pdf#page=9&height=400]]

*Tipo de página: pizarra manuscrita.*

$$
\begin{vmatrix} \dot\varphi_{11} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = \begin{vmatrix} p_{11}\varphi_{11} + p_{12}\varphi_{21} + \dots + p_{1n}\varphi_{n1} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} \begin{matrix} \\ \cdot(-p_{12})\\ \dots\\ \cdot(-p_{1n}) \end{matrix}
$$

(con flechas: $\dot\varphi_{12} = p_{11}\varphi_{12} + p_{12}\varphi_{22} + \dots + p_{1n}\varphi_{n2}$; $\dot\varphi_{1n} = p_{11}\varphi_{1n} + p_{12}\varphi_{2n} + \dots + p_{1n}\varphi_{nn}$)

Multipliquemos la 2.ª fila por $(-p_{12})$, …, la fila $n$-ésima por $(-p_n)$ y sumémoslas todas a la primera fila

$\Rightarrow$ ¡el determinante no cambia!

$\Rightarrow$

> [!warning] ⟦T-L16P09⟧ El texto dice «la fila $n$-ésima por $(-p_n)$», mientras que a la derecha del determinante la fila $n$-ésima lleva el factor $(-p_{1n})$. Por el sentido es $(-p_{1n})$. Se transcribe como en la pizarra.

---

## Diapositiva 10 — Demostración del teorema 4.5.1: dW/dt = Sp P · W ^s10

![[Lec16.pdf#page=10&height=400]]

*Tipo de página: pizarra manuscrita.*

$$
\Rightarrow \begin{vmatrix} p_{11}\varphi_{11} & p_{11}\varphi_{12} & \dots & p_{11}\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \vdots & & & \vdots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = p_{11}W(t)
$$

Así pues, hemos obtenido que

$$
\begin{vmatrix} \dot\varphi_{11} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = p_{11}W(t)
$$

Con los determinantes restantes procedemos de manera análoga

$$
\Rightarrow \frac{dW}{dt} = p_{11}W + p_{22}W + \dots + p_{nn}W = (\operatorname{Sp}\mathbb{P}(t))\,W
$$

$$
\Downarrow
$$

$$
\frac{dW}{W} = \operatorname{Sp}\mathbb{P}\cdot dt \Rightarrow W(t) = C\,e^{\int_{t_0}^{t}\operatorname{Sp}\mathbb{P}(\tau)d\tau}
$$

---

## Diapositiva 11 — Final de la demostración; observaciones ^s11

![[Lec16.pdf#page=11&height=400]]

*Tipo de página: pizarra manuscrita.*

Sea $t = t_0 \Rightarrow W(t_0) = C \Rightarrow$

$$
\Rightarrow W(t) = W(t_0)\,e^{\int_{t_0}^{t}\operatorname{Sp}\mathbb{P}(\tau)d\tau}
$$

**Observación** Si $\varphi_1, \dots, \varphi_n$ son linealmente dependientes, entonces

$$
\exists\, t_0 :\ W(t_0) = 0 \;\Leftrightarrow\; W(t) = 0
$$

**Observación** Consideremos un caso particular de la fórmula de Ostrogradski–Liouville (es decir, consideremos la EDLH-$n$)

$$
x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0, \qquad x = x(t) \in \mathbb{R},
$$

> [!note] El paso $\dfrac{dW}{W} = \operatorname{Sp}\mathbb{P}\,dt$ de la [[Lec16-es#^s10|diapositiva 10]] supone dividir entre $W$; el caso $W \equiv 0$ solo se trata por separado en la observación anterior.

---

## Diapositiva 12 — Caso particular de la EDLH-n: reducción a un sistema ^s12

![[Lec16.pdf#page=12&height=400]]

*Tipo de página: pizarra manuscrita.*

$p_1(t), \dots, p_n(t) \in C(a,b)$

Convertimos la EDLH-$n$ en un sistema

$$
\begin{cases}
\dot y_1 = y_2\\
\dot y_2 = y_3\\
\quad\vdots\\
\dot y_{n-1} = y_n\\
\dot y_n = -p_1(t)y_n - \dots - p_n(t)y_1
\end{cases}
$$

$$
x(t) - \text{solución de la EDLH-}n \;\Leftrightarrow\; \left.\begin{array}{l} y_1(t) = x(t)\\ y_2(t) = \dot x(t)\\ \quad\vdots\\ y_n(t) = x^{(n-1)}(t) \end{array}\right\} - \text{solución del sistema}
$$

Sean $\varphi_1(t), \dots, \varphi_n(t)$ soluciones de la ecuación

---

## Diapositiva 13 — Caso particular de la EDLH-n: fórmula de Liouville ^s13

![[Lec16.pdf#page=13&height=400]]

*Tipo de página: pizarra manuscrita.*

$$
W_{\text{ec}}(t) = \det\begin{pmatrix} \varphi_1 & \varphi_2 & \dots & \varphi_n\\ \dot\varphi_1 & \dot\varphi_2 & \dots & \dot\varphi_n\\ \dots & \dots & \dots & \dots\\ \varphi_1^{(n-1)} & \varphi_2^{(n-1)} & \dots & \varphi_n^{(n-1)} \end{pmatrix}
$$

Pongamos $\tilde\varphi_i = \begin{pmatrix}\varphi_i\\ \dot\varphi_i\\ \vdots\\ \varphi_i^{(n-1)}\end{pmatrix} \Rightarrow W_{\text{sis}}(t) = \det(\tilde\varphi_1 \dots \tilde\varphi_n)$

Por la fórmula de Ostrogradski–Liouville obtenemos para la EDLH-$n$ que

$$
W_{\text{ec}}(t) = W_{\text{ec}}(t_0)\,e^{-\int_{t_0}^{t}p_1(t)dt}, \quad \text{pues}
$$

$\Rightarrow$

---

## Diapositiva 14 — Caso particular (final); ejemplo: un sistema con matriz constante ^s14

![[Lec16.pdf#page=14&height=400]]

*Tipo de página: pizarra manuscrita.*

$$
y = \begin{pmatrix}y_1\\ y_2\\ \vdots\\ y_n\end{pmatrix} \qquad \frac{dy}{dt} = \mathbb{P}(t)y, \text{ donde } \mathbb{P}(t) = \begin{pmatrix} 0 & 1 & 0 & \dots & 0\\ 0 & 0 & 1 & \dots & 0\\ \dots & \dots & \dots & \dots & \dots\\ 0 & 0 & 0 & \dots & 1\\ -p_n & -p_{n-1} & \dots & & -p_1 \end{pmatrix}
$$

$$
\Rightarrow \operatorname{Sp}\mathbb{P}(t) = -p_1
$$

**Ejemplo**

$$
\begin{cases} \dot y_1 = y_1 + 2y_2 + e^t\\ \dot y_2 = 2y_1 + y_2 \end{cases}
\qquad \mathbb{P}(t) = \mathbb{A} = \begin{pmatrix}1 & 2\\ 2 & 1\end{pmatrix}, \quad \mathbb{Q}(t) = \begin{pmatrix}e^t\\ 0\end{pmatrix}
$$

$$
\det(\mathbb{A} - \lambda E) = 0 \qquad \begin{vmatrix} 1-\lambda & 2\\ 2 & 1-\lambda \end{vmatrix} = (1-\lambda)^2 - 4 = 0
$$

$$
(1-\lambda)^2 = 4 \to 1-\lambda = \pm 2 \Rightarrow \lambda_1 = 3, \quad \lambda_2 = -1
$$

---

## Diapositiva 15 — Ejemplo: vectores propios, Φ y Φ⁻¹ ^s15

![[Lec16.pdf#page=15&height=400]]

*Tipo de página: pizarra manuscrita.*

$$
(\mathbb{A} - \lambda E)\begin{pmatrix}y_1\\ y_2\end{pmatrix} = 0
$$

$\boxed{\lambda = 3}$ $\quad \begin{pmatrix}-2 & 2\\ 2 & -2\end{pmatrix}\begin{pmatrix}y_1\\ y_2\end{pmatrix} = \begin{pmatrix}0\\ 0\end{pmatrix}$ $\quad y_1 = y_2 \Rightarrow \gamma_1 = \begin{pmatrix}1\\ 1\end{pmatrix}$

$\boxed{\lambda = -1}$ $\quad \begin{pmatrix}2 & 2\\ 2 & 2\end{pmatrix}\begin{pmatrix}y_1\\ y_2\end{pmatrix} = \begin{pmatrix}0\\ 0\end{pmatrix}$ $\quad y_1 = -y_2 \Rightarrow \gamma_2 = \begin{pmatrix}-1\\ 1\end{pmatrix}$

$$
\Phi(t) = \left(\gamma_1e^{3t}\ \ \gamma_2e^{-t}\right) = \begin{pmatrix} e^{3t} & -e^{-t}\\ e^{3t} & e^{-t} \end{pmatrix}
$$

$$
\Phi^{-1}(t) = \frac12\begin{pmatrix} e^{-3t} & e^{-3t}\\ -e^{t} & e^{t} \end{pmatrix}
$$

$$
\varphi = \Phi\cdot\int\Phi^{-1}\cdot\mathbb{Q}\,dt \Rightarrow
$$

---

## Diapositiva 16 — Ejemplo: solución particular y solución general ^s16

![[Lec16.pdf#page=16&height=400]]

*Tipo de página: pizarra manuscrita.*

$$
\Phi^{-1}\cdot\mathbb{Q} = \frac12\begin{pmatrix} e^{-3t} & e^{-3t}\\ -e^{t} & e^{t} \end{pmatrix}\cdot\begin{pmatrix}e^t\\ 0\end{pmatrix} = \frac12\begin{pmatrix} e^{-2t}\\ -e^{2t} \end{pmatrix}
$$

$$
\int\Phi^{-1}\mathbb{Q}\,dt = \frac12\begin{pmatrix} \int e^{-2t}dt\\ -\int e^{2t}dt \end{pmatrix} = -\frac14\begin{pmatrix} e^{-2t}\\ e^{2t} \end{pmatrix}
$$

$$
\Rightarrow \varphi(t) = \Phi\cdot\left(-\frac14\right)\begin{pmatrix}e^{-2t}\\ e^{2t}\end{pmatrix} = \left(-\frac14\right)\begin{pmatrix} e^{3t} & -e^{-t}\\ e^{3t} & e^{-t} \end{pmatrix}\begin{pmatrix}e^{-2t}\\ e^{2t}\end{pmatrix} =
$$

$$
= \left(-\frac14\right)\begin{pmatrix} e^t - e^t\\ e^t + e^t \end{pmatrix} = -\frac14\begin{pmatrix}0\\ 2e^t\end{pmatrix} = -\frac12\begin{pmatrix}0\\ e^t\end{pmatrix}
$$

$$
y(t) = \Phi\cdot C + \varphi(t) = c_1\begin{pmatrix}e^{3t}\\ e^{3t}\end{pmatrix} + c_2\begin{pmatrix}-e^{-t}\\ e^{-t}\end{pmatrix} - \frac12\begin{pmatrix}0\\ e^t\end{pmatrix}
$$

---

## Diapositiva 17 — The last but not least ^s17

![[Lec16.pdf#page=17&height=400]]

*Sección: Cap. 3 (así en la cabecera) / §5. Tipo de página: diapositiva impresa, 7 / 7 (diapositiva humorística).*

$$
y = \frac{\ln\left(\frac{x}{m} - sa\right)}{r^2}
$$

$$
yr^2 = \ln\left(\frac{x}{m} - sa\right)
$$

$$
e^{yr^2} = \frac{x}{m} - sa
$$

$$
me^{yr^2} = x - sam
$$

$$
\boxed{me^{rry} = x - mas}
$$
