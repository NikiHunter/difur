---
title: "Lecture 7"
lecture: 7
date: 2025-10-16
source: "[[Lec07.pdf]]"
pdf_pages: 15
printed_slides: 6
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-1]
---

# Lecture 7 — The Lipschitz condition: global and local, the criterion via a continuous Jacobian, Lipschitz continuity on compact sets

> [!info] Source and numbering
> File `Источники/PDF/Lec07.pdf`, **15 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> The footer of the typeset slides shows “6” — this is a counter of typeset slides; the handwritten boards are inserted between them and have no numbering of their own, so the counter does not match the number of PDF pages (15).
> Date on the title slide: 2025-10-16. See also [[Source manifest|MANIFEST]] and [[Issues register]].

> [!warning] How to read the formulas
> The text layer of the PDF uses Computer Modern fonts, so mathematical symbols are extracted with distortions. All formulas marked `⟦F-…⟧` were restored from the visual rendering of the page and need to be checked against the embedded PDF. The handwritten boards were transcribed by hand.

---

## Slide 1 — Differential equations ^s1

![[Lec07.pdf#page=1&height=400]]

*Page type: Typeset slide.*

lecture 7 October 16, 2025

---

## Slide 2 — Quote of the day: ^s2

![[Lec07.pdf#page=2&height=400]]

*Page type: Typeset slide.*

“I'm in a bad mood... Got out of bed on the wrong side... Got on the wrong broomstick... And flew off in the wrong direction too... ”

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec07.pdf#page=3&height=400]]

*Page type: Typeset slide.*

Let us talk about the Lipschitz condition and prove the theorem on the criterion of local Lipschitz continuity for functions.

---

## Slide 4 — §3. Lipschitz condition ^s4

![[Lec07.pdf#page=4&height=400]]

*Section: Chapter 2. Systems of DEs / §3. Lipschitz condition. Page type: Typeset slide.*

Consider $f:G\subset\mathbb{R}^{m+1}_{t,x}\to\mathbb{R}^m$. Let $H\subset G$.

**Definition 2.3.1.** We say that a function $f$ satisfies the Lipschitz condition in the variable $x$ in $H$

$$
f\in\mathrm{Lip}_x(H)
$$

if $\exists L>0$ $\forall(t,x^1),(t,x^2)\in H$

$$
|f(t,x^1)-f(t,x^2)|\leqslant L|x^1-x^2|.
$$

Figure on the slide: the set $H$ and the points $(t,x_1)$, $(t,x_2)$ on one vertical line $t=\mathrm{const}$.

---

## Slide 5 — Local Lipschitz condition ^s5

![[Lec07.pdf#page=5&height=400]]

*Section: Chapter 2. Systems of DEs / §3. Lipschitz condition. Page type: Typeset slide.*

**Definition 2.3.2.** We say that a function $f$ satisfies the Lipschitz condition locally in the variable $x$ in $H$

$$
f\in\mathrm{Lip}_{x,loc}(H)
$$

if $\forall(t^0,x^0)\in H$ there is a neighbourhood $U=U(t^0,x^0)$ such that $f\in\mathrm{Lip}_x(U)$.

Figure on the slide: the set $H$ with neighbourhoods $U_1$ and $U_2$ of two points.

---

## Slide 6 — Refresher: the Jacobian matrix (board) ^s6

![[Lec07.pdf#page=6&height=400]]

*Page type: Handwritten board (no text layer).*

$f:G\subset\mathbb{R}^{m+1}_{t,x}\to\mathbb{R}^m$, $f=(f_1,\dots,f_m)^T$.

$$\frac{\partial f_i}{\partial x_1}=\lim_{h\to0}\frac{f_i(t,x_1+h,x_2,\dots,x_m)-f_i(t,x_1,x_2,\dots,x_m)}{h}.$$

$\dfrac{\partial f}{\partial x_i}=\left(\dfrac{\partial f_1}{\partial x_i},\dots,\dfrac{\partial f_m}{\partial x_i}\right)^T$; $\dfrac{\partial f}{\partial x}\in C(G)$ if $\forall$ entry of the matrix $\dfrac{\partial f}{\partial x}$ is continuous.

$$\frac{\partial f}{\partial x}=\left(\frac{\partial f_i}{\partial x_j}\right)_{i,j=1}^{m}\;\text{— the Jacobian matrix (the Jacobian).}$$

> [!warning] ⟦U-L07P06⟧ The page is upside down in the PDF; the content was restored from the inverted rendering.

---

## Slide 7 — Criterion of (local) Lipschitz continuity for functions ^s7

![[Lec07.pdf#page=7&height=400]]

*Section: Chapter 2. Systems of DEs / §3. Lipschitz condition. Page type: Typeset slide.*

**Theorem 2.3.1.** Let $G\subset\mathbb{R}^{m+1}_{t,x}$, $f:G\to\mathbb{R}^m$. Then

$$
\frac{\partial f}{\partial x}\in C(G)\ \Rightarrow\ f\in\mathrm{Lip}_{x,loc}(G).
$$

**Corollary.** Let $G$ be convex and let $\bigl\|\frac{\partial f}{\partial x}\bigr\|\leqslant M$ in $G$. Then $f\in\mathrm{Lip}_x(G)$ with Lipschitz constant $L=mM$.

---

## Slide 8 — Proof of Theorem 2.3.1, beginning (board) ^s8

![[Lec07.pdf#page=8&height=400]]

*Page type: Handwritten board (no text layer).*

**Figure (extracted):** ![[Lec07_с08_область_U.png]]

**Proof (Theorem 2.3.1).** Take $(t_0,x_0)\in G$, $\overline{U}\subset G$ (figure: the neighbourhood $U$ of the point $(t_0,x_0)$ inside $G$).

$\dfrac{\partial f}{\partial x}\in C(G)$ $\Rightarrow$ $\left\|\dfrac{\partial f}{\partial x}\right\|\le M$ in $\overline U$ $\Rightarrow$ $\left|\dfrac{\partial f_i}{\partial x_j}(t,x)\right|\le M$ $\forall(t,x)\in\overline U$.

We show that $U$ can be taken as the required neighbourhood, and $L=n\cdot M$.

> [!warning] ⟦F-L07P08⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---

## Slide 9 — Proof of Theorem 2.3.1, the scalar function (board) ^s9

![[Lec07.pdf#page=9&height=400]]

*Page type: Handwritten board (no text layer).*

Consider $(t,\bar{x})$ and $(t,\bar{\bar{x}})\in U$. We check that $|f(t,\bar x)-f(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|$, i.e. we show that $\forall i=1,\dots,n$: $|f_i(t,\bar x)-f_i(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|$.

Consider the scalar function of a scalar argument $s$: $g(s):=f_i(t,\bar x+s(\bar{\bar x}-\bar x))$, $s\in[0,1]$. Clearly $g(0)=f_i(t,\bar x)$, $g(1)=f_i(t,\bar{\bar x})$.

---

## Slide 10 — Proof of Theorem 2.3.1, Lagrange's formula (board) ^s10

![[Lec07.pdf#page=10&height=400]]

*Page type: Handwritten board (no text layer).*

$|f_i(t,\bar x)-f_i(t,\bar{\bar x})|=|g(0)-g(1)|=|g'(\theta)(1-0)|=|g'(\theta)|$ — Lagrange's formula.

$g(s)=f_i\!\left(t,(\bar x_1,\dots,\bar x_m)^T+s(\bar{\bar x}_1-\bar x_1,\dots,\bar{\bar x}_m-\bar x_m)^T\right)$;
$$g'(s)=\sum_{j=1}^{n}\frac{\partial f_i}{\partial x_j}\langle\bar{\bar x}_j-\bar x_j\rangle\Rightarrow|g'(s)|\le n\cdot M|\bar x-\bar{\bar x}|\Rightarrow|g(1)-g(0)|\le nM|\bar x-\bar{\bar x}|.$$

---

## Slide 11 — Lipschitz functions on compact sets — statement (board) ^s11

![[Lec07.pdf#page=11&height=400]]

*Page type: Handwritten board (no text layer).*

**Figure (extracted):** ![[Lec07_с11_компакт_K.png]]

**Lipschitz functions on compact sets. Theorem 2.3.2.** Let $G\subset\mathbb{R}^{m+1}_{t,x}$, $f:G\to\mathbb{R}^m$, $f\in C(G)$, $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$.

Then on every compact set $K\subset G$ the function $f$ satisfies the Lipschitz condition, i.e. $f\in\mathrm{Lip}_x(K)$. Figure: the compact set $K$ inside the domain $G$.

---

## Slide 12 — Proof of Theorem 2.3.2, beginning (board) ^s12

![[Lec07.pdf#page=12&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Theorem 2.3.2).** We argue by contradiction: $A\Rightarrow B\iff\neg B\Rightarrow\neg A$.

$\exists\,K\subset G$: $\forall L>0$ $\exists\,(t,x_1)$ and $(t,x_2)\in K$ such that $|f(t,x_1)-f(t,x_2)|>L|x_1-x_2|$.

Consider $\{L_m\}$: $L_m>0$, $L_m\to+\infty$ for $m\to+\infty$ $\Rightarrow$ there are $\{(t_m,\bar x_m)\}$, $\{(t_m,\bar{\bar x}_m)\}$ such that $|f(t_m,\bar x_m)-f(t_m,\bar{\bar x}_m)|>L_m|\bar x_m-\bar{\bar x}_m|$ $(*)$.

$\{(t_{m_k},\bar x_{m_k})\}\subset K$ $\Rightarrow$ $(t_{m_k},\bar x_{m_k})\to(t_0,\bar x_0)\in K$ as $k\to\infty$. From $\{(t_m,\bar{\bar x}_m)\}$ we pick the subsequence with the same indices $m_k$ as for $\{(t_m,\bar x_m)\}$.

---

## Slide 13 — Proof of Theorem 2.3.2, case 1 (board) ^s13

![[Lec07.pdf#page=13&height=400]]

*Page type: Handwritten board (no text layer).*

**Figure (extracted):** ![[Lec07_с13_последовательности.png]]

From the selected indices we pick a convergent subsequence $\{(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\}$: $(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\mapsto(t_0,\bar{\bar x}_0)\in K$ as $\ell\to\infty$. Figure: two sequences of points contracting to $(t_0,\bar x_0)$.

**1.** $\bar x_0=\bar{\bar x}_0=:x_0$ $\Rightarrow$ $(t_0,x_0)\in K$.

$f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$ $\Rightarrow$ $\exists\,U\ni(t_0,x_0)$ and $\exists\,L_0>0$: $\forall(t,x_1),(t,x_2)\in U$ $|f(t,x_1)-f(t,x_2)|\le L_0|x_1-x_2|$ (here $(**)$ holds).

---

## Slide 14 — Proof of Theorem 2.3.2, case 2 (board) ^s14

![[Lec07.pdf#page=14&height=400]]

*Page type: Handwritten board (no text layer).*

On the other hand: $(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})\mapsto(t_0,x_0)$ and $(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\mapsto(t_0,x_0)$ as $\ell\to+\infty$.

I.e. for sufficiently large $m$ the points $(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})$ and $(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})$ fall into $U$. But then $(*)$ contradicts $(**)$.⚡

**2.** $\bar x_0\ne\bar{\bar x}_0$. Consider $\mathcal{F}(t,x,y)=\dfrac{|f(t,x)-f(t,y)|}{|x-y|}$, defined for the points $(t,x)\in G$, $(t,y)\in G$, $x\ne y$. $\mathcal{F}$ is continuous in some neighbourhood of $V(t_0,\bar x_0,\bar{\bar x}_0)$.

---

## Slide 15 — End of the proof of Theorem 2.3.2 (board) ^s15

![[Lec07.pdf#page=15&height=400]]

*Page type: Handwritten board (no text layer).*

$\Rightarrow\exists\,\tilde L:\mathcal{F}\le\tilde L$ in $V$ (in some neighbourhood).

But for sufficiently large $l$ $(t_{m_{k_\ell}},\bar x_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\in V$, and then
$$\mathcal{F}(t_{m_{k_\ell}},\bar x_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})=\frac{|f(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})-f(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})|}{|\bar x_{m_{k_\ell}}-\bar{\bar x}_{m_{k_\ell}}|}<\tilde L\quad(***)$$

And $(***)$ contradicts $(*)$. ⚡ The theorem is proved.

---
