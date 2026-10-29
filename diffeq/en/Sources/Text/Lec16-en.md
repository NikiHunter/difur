---
title: "Lecture 16"
lecture: 16
date: 2025-12-18
source: "[[Lec16.pdf]]"
pdf_pages: 17
printed_slides: 7
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-2]
---

# Lecture 16 — The Ostrogradsky–Liouville formula, the lemma on differentiating a determinant, an example of solving an inhomogeneous system

> [!info] Source and numbering
> File `Источники/PDF/Lec16.pdf` (original name `ode25_26_lecture_16_notes.pdf`), **17 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> 7 typeset slides (counter `k / 7`), 10 handwritten boards (pages 7–16).
> Date on the title slide: December 18, 2025. The header of slides 4–7 says “Ch. 3. Linear DEs of higher orders”, while the statements are numbered 4.5.x (Chapter 4) — ⟦S-L16P04⟧. See also [[Source manifest|MANIFEST]] and [[Issues register]].

---

## Slide 1 — Differential equations ^s1

![[Lec16.pdf#page=1&height=400]]

*Page type: Typeset slide (title), 1 / 7.*

Differential equations. Lecture 16. December 18, 2025. © D. E. Apushkinskaya (RUDN).

---

## Slide 2 — Quote of the day: ^s2

![[Lec16.pdf#page=2&height=400]]

*Page type: Typeset slide, 2 / 7.*

One lecture left

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec16.pdf#page=3&height=400]]

*Page type: Typeset slide, 3 / 7.*

- We prove the Ostrogradsky–Liouville formula.

---

## Slide 4 — §5. The Ostrogradsky–Liouville formula ^s4

![[Lec16.pdf#page=4&height=400]]

*Section: Ch. 3. Linear DEs of higher orders (as in the header) / §5. The Ostrogradsky–Liouville formula. Page type: Typeset slide, 4 / 7.*

$$
\frac{dx}{dt} = \mathbb{P}(t)x, \quad x \in \mathbb{R}^n, \quad \mathbb{P}(t) = \begin{pmatrix} p_{11}(t) & \dots & p_{1n}(t)\\ \dots & \dots & \dots\\ p_{n1}(t) & \dots & p_{nn}(t) \end{pmatrix},
$$

$$
\mathbb{P}(t) \in C(a, b)
$$

Consider $n$ solutions of the system $\varphi_1(t), \dots, \varphi_n(t)$ and the determinant

$$
W(t) = \det(\varphi_1(t) \dots \varphi_n(t))
$$

**Definition 4.5.1** The *trace* of a matrix $\mathbb{P}(t)$ is

$$
\operatorname{Sp}\mathbb{P}(t) = \operatorname{Tr}\mathbb{P}(t) = p_{11}(t) + \dots p_{nn}(t)
$$

---

## Slide 5 — Theorem 4.5.1 ^s5

![[Lec16.pdf#page=5&height=400]]

*Section: Ch. 3 (as in the header) / §5. Page type: Typeset slide, 5 / 7.*

**Theorem 4.5.1**

$$
W(t) = W(t_0)\,e^{\int_{t_0}^{t_1}\operatorname{Tr}\mathbb{P}(\tau)d\tau}, \qquad \forall t_0, t \in (a, b)
$$

> [!warning] ⟦T-L16P05⟧ The upper limit of the integral in the exponent is printed as $t_1$, although the left-hand side and the quantifier have $t$; in the final formula on the board ([[Lec16-en#^s11|slide 11]]) the upper limit is $t$. Written as on the slide.

---

## Slide 6 — Remark and Lemma 4.5.1 ^s6

![[Lec16.pdf#page=6&height=400]]

*Section: Ch. 3 (as in the header) / §5. Page type: Typeset slide, 6 / 7.*

**Remark** Consider the determinant

$$
\Delta(t) = \begin{vmatrix} a_{11}(t) & \dots & a_{1n}(t)\\ \dots & \dots & \dots\\ a_{n1}(t) & \dots & a_{nn}(t) \end{vmatrix}
$$

**Lemma 4.5.1**

$$
\frac{d}{dt}\Delta(t) = \begin{vmatrix} \dot a_{11}(t) & \dots & \dot a_{1n}(t)\\ \dots & \dots & \dots\\ a_{n1}(t) & \dots & a_{nn}(t) \end{vmatrix} + \dots + \begin{vmatrix} a_{11}(t) & \dots & a_{1n}(t)\\ \dots & \dots & \dots\\ \dot a_{n1}(t) & \dots & \dot a_{nn}(t) \end{vmatrix}
$$

---

## Slide 7 — Proof of Lemma 4.5.1; beginning of the proof of Theorem 4.5.1 ^s7

![[Lec16.pdf#page=7&height=400]]

*Page type: Handwritten board.*

Proof (of Lemma 4.5.1)

$$
\Delta(t) = \sum_{i_1\dots i_n} (-1)^{\sigma(i_1\dots i_n)}\, a_{1i_1}a_{2i_2}\dots a_{ni_n},
$$

here $\sigma$ is the parity of the permutation

Then

$$
\dot\Delta(t) = \sum_{i_1\dots i_n} (-1)^{\sigma(i_1\dots i_n)}\bigl[\dot a_{1i_1}a_{2i_2}\dots a_{ni_n} +
$$

$$
+ a_{1i_1}\dot a_{2i_2}\dots a_{ni_n} + \dots + a_{1i_1}a_{2i_2}\dots\dot a_{ni_n}\bigr] \qquad ∎
$$

Proof (of Theorem 4.5.1)

From now on in the proof we omit the arguments

Consider $\varphi_1 = \begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix}, \dots, \varphi_n = \begin{pmatrix}\varphi_{1n}\\ \varphi_{2n}\\ \vdots\\ \varphi_{nn}\end{pmatrix} \Rightarrow$

---

## Slide 8 — Proof of Theorem 4.5.1: the derivative of W ^s8

![[Lec16.pdf#page=8&height=400]]

*Page type: Handwritten board.*

$$
W(t) = \det(\varphi_1 \dots \varphi_n)
$$

$$
\frac{dW}{dt} \underset{\text{Lemma 4.5.1}}{=} \begin{vmatrix} \dot\varphi_{11} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \dots & \varphi_{2n}\\ \dots & \dots & \dots\\ \varphi_{n1} & \dots & \varphi_{nn} \end{vmatrix} + \begin{vmatrix} \varphi_{11} & \dots & \varphi_{1n}\\ \dot\varphi_{21} & \dots & \dot\varphi_{2n}\\ \dots & \dots & \dots\\ \varphi_{n1} & \dots & \varphi_{nn} \end{vmatrix} + \dots + \begin{vmatrix} \varphi_{11} & \dots & \varphi_{1n}\\ \varphi_{21} & \dots & \varphi_{2n}\\ \dots & \dots & \dots\\ \dot\varphi_{n1} & \dots & \dot\varphi_{nn} \end{vmatrix}
$$

$$
\underbrace{\frac{d}{dt}\varphi_1}_{\shortparallel\ \mathbb{P}\cdot\varphi_1} = \frac{d}{dt}\begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix}
$$

$$
\mathbb{P}\cdot\varphi_1 = \begin{pmatrix} p_{11} & \dots & p_{1n}\\ p_{21} & \dots & p_{2n}\\ \dots & \dots & \dots\\ p_{n1} & \dots & p_{nn} \end{pmatrix}\begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix} = \begin{pmatrix} p_{11}\varphi_{11} + p_{12}\varphi_{21} + \dots + p_{1n}\varphi_{n1}\\ p_{21}\varphi_{11} + p_{22}\varphi_{21} + \dots + p_{2n}\varphi_{n1}\\ \dots\dots\dots\dots\\ p_{n1}\varphi_{11} + p_{n2}\varphi_{21} + \dots + p_{nn}\varphi_{n1} \end{pmatrix}
$$

(the first row of the result is highlighted in green; below in green: $\frac{d}{dt}\varphi_2$, $\frac{d}{dt}\varphi_3$, …, $\frac{d}{dt}\varphi_n$)

---

## Slide 9 — Proof of Theorem 4.5.1: transforming the first determinant ^s9

![[Lec16.pdf#page=9&height=400]]

*Page type: Handwritten board.*

$$
\begin{vmatrix} \dot\varphi_{11} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = \begin{vmatrix} p_{11}\varphi_{11} + p_{12}\varphi_{21} + \dots + p_{1n}\varphi_{n1} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} \begin{matrix} \\ \cdot(-p_{12})\\ \dots\\ \cdot(-p_{1n}) \end{matrix}
$$

(with arrows: $\dot\varphi_{12} = p_{11}\varphi_{12} + p_{12}\varphi_{22} + \dots + p_{1n}\varphi_{n2}$; $\dot\varphi_{1n} = p_{11}\varphi_{1n} + p_{12}\varphi_{2n} + \dots + p_{1n}\varphi_{nn}$)

Multiply the 2nd row by $(-p_{12})$, …, the $n$-th row by $(-p_n)$ and add them all to the first row

$\Rightarrow$ the determinant does not change!

$\Rightarrow$

> [!warning] ⟦T-L16P09⟧ The text says “the $n$-th row by $(-p_n)$”, while to the right of the determinant the $n$-th row has the factor $(-p_{1n})$. The meaning is $(-p_{1n})$. Written as on the board.

---

## Slide 10 — Proof of Theorem 4.5.1: dW/dt = Sp P · W ^s10

![[Lec16.pdf#page=10&height=400]]

*Page type: Handwritten board.*

$$
\Rightarrow \begin{vmatrix} p_{11}\varphi_{11} & p_{11}\varphi_{12} & \dots & p_{11}\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \vdots & & & \vdots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = p_{11}W(t)
$$

So we have obtained that

$$
\begin{vmatrix} \dot\varphi_{11} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = p_{11}W(t)
$$

We treat the remaining determinants in the same way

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

## Slide 11 — End of the proof; remarks ^s11

![[Lec16.pdf#page=11&height=400]]

*Page type: Handwritten board.*

Let $t = t_0 \Rightarrow W(t_0) = C \Rightarrow$

$$
\Rightarrow W(t) = W(t_0)\,e^{\int_{t_0}^{t}\operatorname{Sp}\mathbb{P}(\tau)d\tau}
$$

**Remark** If $\varphi_1, \dots, \varphi_n$ are linearly dependent, then

$$
\exists\, t_0 :\ W(t_0) = 0 \;\Leftrightarrow\; W(t) = 0
$$

**Remark** Consider a special case of the Ostrogradsky–Liouville formula (i.e. consider the HLDE-$n$)

$$
x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0, \qquad x = x(t) \in \mathbb{R},
$$

> [!note] The step $\dfrac{dW}{W} = \operatorname{Sp}\mathbb{P}\,dt$ on [[Lec16-en#^s10|slide 10]] assumes division by $W$; the case $W \equiv 0$ is treated separately only in the remark above.

---

## Slide 12 — Special case for the HLDE-n: reduction to a system ^s12

![[Lec16.pdf#page=12&height=400]]

*Page type: Handwritten board.*

$p_1(t), \dots, p_n(t) \in C(a,b)$

We turn the HLDE-$n$ into a system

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
x(t) - \text{solution of the HLDE-}n \;\Leftrightarrow\; \left.\begin{array}{l} y_1(t) = x(t)\\ y_2(t) = \dot x(t)\\ \quad\vdots\\ y_n(t) = x^{(n-1)}(t) \end{array}\right\} - \text{solution of the system}
$$

Let $\varphi_1(t), \dots, \varphi_n(t)$ be solutions of the equation

---

## Slide 13 — Special case for the HLDE-n: Liouville's formula ^s13

![[Lec16.pdf#page=13&height=400]]

*Page type: Handwritten board.*

$$
W_{\text{eq}}(t) = \det\begin{pmatrix} \varphi_1 & \varphi_2 & \dots & \varphi_n\\ \dot\varphi_1 & \dot\varphi_2 & \dots & \dot\varphi_n\\ \dots & \dots & \dots & \dots\\ \varphi_1^{(n-1)} & \varphi_2^{(n-1)} & \dots & \varphi_n^{(n-1)} \end{pmatrix}
$$

Set $\tilde\varphi_i = \begin{pmatrix}\varphi_i\\ \dot\varphi_i\\ \vdots\\ \varphi_i^{(n-1)}\end{pmatrix} \Rightarrow W_{\text{sys}}(t) = \det(\tilde\varphi_1 \dots \tilde\varphi_n)$

By the Ostrogradsky–Liouville formula we get for the HLDE-$n$ that

$$
W_{\text{eq}}(t) = W_{\text{eq}}(t_0)\,e^{-\int_{t_0}^{t}p_1(t)dt}, \quad \text{since}
$$

$\Rightarrow$

---

## Slide 14 — Special case (end); example: a system with a constant matrix ^s14

![[Lec16.pdf#page=14&height=400]]

*Page type: Handwritten board.*

$$
y = \begin{pmatrix}y_1\\ y_2\\ \vdots\\ y_n\end{pmatrix} \qquad \frac{dy}{dt} = \mathbb{P}(t)y, \text{ where } \mathbb{P}(t) = \begin{pmatrix} 0 & 1 & 0 & \dots & 0\\ 0 & 0 & 1 & \dots & 0\\ \dots & \dots & \dots & \dots & \dots\\ 0 & 0 & 0 & \dots & 1\\ -p_n & -p_{n-1} & \dots & & -p_1 \end{pmatrix}
$$

$$
\Rightarrow \operatorname{Sp}\mathbb{P}(t) = -p_1
$$

**Example**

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

## Slide 15 — Example: eigenvectors, Φ and Φ⁻¹ ^s15

![[Lec16.pdf#page=15&height=400]]

*Page type: Handwritten board.*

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

## Slide 16 — Example: particular and general solution ^s16

![[Lec16.pdf#page=16&height=400]]

*Page type: Handwritten board.*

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

## Slide 17 — The last but not least ^s17

![[Lec16.pdf#page=17&height=400]]

*Section: Ch. 3 (as in the header) / §5. Page type: Typeset slide, 7 / 7 (a joke slide).*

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
