---
title: "Lecture 5"
lecture: 5
date: 2025-10-02
source: "[[Lec05.pdf]]"
pdf_pages: 18
printed_slides: 10
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-1]
---

# Lecture 5 — Euler polygons, uniform boundedness and equicontinuity, Arzelà–Ascoli, completion of the proof of Peano's theorem

> [!info] Source and numbering
> File `Источники/PDF/Lec05.pdf`, **18 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> The footer of the typeset slides shows “10” — this is a counter of typeset slides; the handwritten boards are inserted between them and have no numbering of their own, so the counter does not match the number of PDF pages (18).
> Date on the title slide: 2025-10-02. See also [[Source manifest|MANIFEST]] and [[Issues register]].

> [!warning] How to read the formulas
> The text layer of the PDF uses Computer Modern fonts, so mathematical symbols are extracted with distortions. All formulas marked `⟦F-…⟧` were restored from the visual rendering of the page and need to be checked against the embedded PDF. The handwritten boards were transcribed by hand.

---

## Slide 1 — Differential equations ^s1

![[Lec05.pdf#page=1&height=400]]

*Page type: Typeset slide.*

lecture 5 October 2, 2025

---

## Slide 2 — Quote of the day: ^s2

![[Lec05.pdf#page=2&height=400]]

*Section: Chapter 1. First-order ODEs. Page type: Typeset slide.*

Anything can be explained, but not to everyone

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec05.pdf#page=3&height=400]]

*Section: Chapter 1. First-order ODEs. Page type: Typeset slide.*

Let us keep suffering over the proof of Peano's theorem.

---

## Slide 4 — §4. Peano's theorem ^s4

![[Lec05.pdf#page=4&height=400]]

*Section: Chapter 1. First-order ODEs / §4. Peano's theorem. Page type: Typeset slide.*

$$
\frac{dx}{dt}=f(t,x),\qquad f\in C(G),\qquad G\subset\mathbb{R}^2_{t,x} \qquad (1.4.1)
$$

**Theorem 1.4.1 (Peano's theorem).** Let $f\in C(G)$. Then $\forall(t_0,x_0)\in G$ there exists a solution of the Cauchy problem with initial data $(t_0,x_0)$.

---

## Slide 5 — Proof of Peano's theorem, step 1 — the rectangle (board) ^s5

![[Lec05.pdf#page=5&height=400]]

*Page type: Handwritten board (no text layer).*

**Figure (extracted):** ![[Lec05_с05_прямоугольник_R.png]]

**Proof (Peano's theorem — Theorem 1.4.1).** It is now enough for us to prove that $\exists$ a solution of the integral equation $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds$.

1) Construct in $G$ a rectangle $R=\{(t,x):|t-t_0|\le a,\;|x-x_0|\le b\}$; $a,b$ is chosen so that $R\subset G$. Figure: the rectangle $R$ with the point $(t_0,x_0)$ inside.

$R$ can always be constructed, since $G$ is a domain. $R$ is a bounded closed set $\Rightarrow$ $R$ is compact.

---

## Slide 6 — Proof of Peano's theorem, steps 2–3 — M, h and the Euler polygon (board) ^s6

![[Lec05.pdf#page=6&height=400]]

*Page type: Handwritten board (no text layer).*

**Figure (extracted):** ![[Lec05_с06_ломаная_Эйлера.png]]

$R\subset G$, $R$ is compact, $f\in C(G)$ $\Rightarrow$ $f\in C(R)$ and $f$ attains its largest and smallest values on $R$.

2) $M:=\max\limits_{(t,x)\in R}|f(t,x)|$, $h:=\min\left\{a,\dfrac{b}{M}\right\}$.

We prove that a solution of the integral equation exists on $[t_0,t_0+h]$.

3) Consider the partition $[t_0,t_0+h]$ ($t_0<t_1<t_2<\dots<t_k=t_0+h$) and construct the Euler polygon. Figure: a yellow polygonal line with nodes $t_0,t_1,t_2,t_k$.

---

## Slide 7 — Euler polygon ^s7

![[Lec05.pdf#page=7&height=400]]

*Section: Chapter 1. First-order ODEs / §4. Peano's theorem. Page type: Typeset slide.*

$$g(t)=\begin{cases}x_0+f(t_0,x_0)(t-t_0),&t\in[t_0,t_1],\\ g(t_1)+f(t_1,g(t_1))(t-t_1),&t\in[t_1,t_2],\\ \dots\ \dots\ \dots\ \dots\\ g(t_m)+f(t_m,g(t_m))(t-t_m),&t\in[t_m,t_{m+1}].\end{cases}$$

We set $g'(t_0)=f(t_0,x_0)$, $g'(t_k)=f(t_k,g(t_k))$.

We have defined the function $g'(t)$. Of course, it will not be continuous (it will have jumps at the points $t_0,t_1,\ldots$).

---

## Slide 8 — Euler polygon ^s8

![[Lec05.pdf#page=8&height=400]]

*Section: Chapter 1. First-order ODEs / §4. Peano's theorem. Page type: Typeset slide.*

$$
R:=\{(t,x):|t-t_0|\leqslant a,\ |x-x_0|\leqslant b\}\subset G
$$

$R$ is a closed bounded set. $f\in C(G)\Rightarrow f\in C(R)$.

Denote $\max\limits_R|f(t,x)|=M$ and $h=\min\{a,\frac bm\}$.

**Lemma 1.4.2.** Let $t_0<t_1<\dots<t_k=t_0+h$. Then the Euler polygon $g(t)$ has the following properties:

1. $g(t)$ is defined on $[t_0,t_0+h]$;
2. $(t,g(t))\in R$, $t\in[t_0,t_0+h]$;
3. $g(t)=x_0+\displaystyle\int_{t_0}^{t}g'(s)ds$, $t\in[t_0,t_0+h]$.

> [!warning] ⟦S-L05P08⟧ On the typeset slide the denominator of $h=\min\{a,b/m\}$ has a lowercase $m$, whereas $M=\max_R|f|$ is defined above; the board of lecture 5 (slide 6) has $h=\min\{a,b/M\}$. Probably a misprint in the source.

---

## Slide 9 — Proof of Lemma 1.4.2, base of induction (board) ^s9

![[Lec05.pdf#page=9&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Lemma 1.4.2).** We prove the lemma for $[t_0,t_m]$, $m=1,2,\dots,k-1$, and then use induction on $m$.

**Base:** $m=1$, $[t_0,t_1]$ $\Rightarrow$ on $[t_0,t_1]$ $g(t)=x_0+f(t_0,x_0)(t-t_0)$.

1) $g(t)$ is defined ✓.

2) $g'(t)=f(t_0,x_0)$, $t\in[t_0,t_1]$; $x_0+\displaystyle\int_{t_0}^{t}g'(s)ds=x_0+\int_{t_0}^{t}f(t_0,x_0)ds=x_0+f(t_0,x_0)(t-t_0)=g(t)$ ✓.

3) $(t_0,x_0)\in R$ $\Rightarrow$ $|f(t_0,x_0)|\le M$; $|g(t)-x_0|=\left|\displaystyle\int_{t_0}^{t}g'(s)ds\right|=\left|\int_{t_0}^{t}f(t_0,x_0)ds\right|\le|f(t_0,x_0)|\cdot|t-t_0|\le Mh\le M\dfrac{b}{M}=b$. Together with $|t-t_0|\le h\le a$ this gives $(t,g(t))\in R$ ✓. I.e. the base of induction ($m=1$) is checked.

> [!warning] ⟦F-L05P09⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---

## Slide 10 — Proof of Lemma 1.4.2, induction step (board) ^s10

![[Lec05.pdf#page=10&height=400]]

*Page type: Handwritten board (no text layer).*

**Induction hypothesis:** the three statements of the lemma have been proved on the intervals $[t_0,t_m]$.

**Induction step:** $[t_0,t_m]\mapsto[t_0,t_{m+1}]$. $(t_m,g(t_m))\in R\subset G$; $g'(t)=f(t_m,g(t_m))$ $\forall t\in[t_m,t_{m+1}]$; item 3 is proved in the same way as the base.

2) $(t,g(t))$: $|t-t_0|\le h\le a$; $|g(t)-x_0|=\left|\displaystyle\int_{t_0}^{t}g'(s)ds\right|$. On $[t_0,t]$ for $t\in[t_0,t_{m+1}]$ the function $g'(s)$ is piecewise constant and takes the values $f(t_0,x_0)$, $f(t_1,g(t_1))$, …, $f(t_m,g(t_m))$, all $\in R$. Therefore $\displaystyle\int_{t_0}^{t}g'(s)ds\le M(t-t_0)\le Mh\le b$ $\Rightarrow$ $(t,g(t))\in R$.

> [!warning] ⟦F-L05P10⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---

## Slide 11 — Euler polygon ^s11

![[Lec05.pdf#page=11&height=400]]

*Section: Chapter 1. First-order ODEs / §4. Peano's theorem. Page type: Typeset slide.*

**Lemma 1.4.3.** Let $\forall\varepsilon>0$ $\exists\delta>0$ such that for a partition

$$
t_0<t_1<\dots<t_k=t_0+h
$$

the inequality holds

$$
\max|t_{m+1}-t_m|<\delta,\qquad m=0,\dots,k-1.
$$

Then for the Euler polygon built on this partition the inequality holds

$$
|g'(t)-f(t,g(t))|<\varepsilon,\qquad t\in[t_0,t_0+h].
$$

---

## Slide 12 — Proof of Lemma 1.4.3 (board) ^s12

![[Lec05.pdf#page=12&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Lemma 1.4.3).** $f\in C(R)$, $R\subset G$, $R$ is a closed bounded set $\Rightarrow$ $f$ is uniformly continuous on $R$:
$$\forall\varepsilon>0\;\exists\Delta>0:\forall(t,x),(t',x')\in R,\quad|t-t'|<\Delta,\;|x-x'|<\Delta\Rightarrow|f(t,x)-f(t',x')|<\varepsilon.$$

Now consider $\delta=\min\left\{h,\dfrac{\Delta}{M}\right\}$, $t\in[t_0,t_0+h]$, $t\in[t_m,t_{m+1})$. Then $g'(t)=f(t_m,g(t_m))$ and
$$|g'(t)-f(t,g(t))|=|f(t_m,g(t_m))-f(t,g(t))|.$$

$|t-t_m|<\delta\le\Delta$ by the hypothesis of the lemma; $|g(t)-g(t_m)|=|f(t_m,g(t_m))|\cdot|t-t_m|\le M\delta\le M\dfrac{\Delta}{M}=\Delta$ $\Rightarrow$ $|g'(t_m)-f(t,g(t))|=|f(t_m,g(t_m))-f(t,g(t))|<\varepsilon$.

---

## Slide 13 — Uniform boundedness and equicontinuity ^s13

![[Lec05.pdf#page=13&height=400]]

*Section: Chapter 1. First-order ODEs / §4. Peano's theorem. Page type: Typeset slide.*

**Definition 1.4.2.** A sequence of functions $\{g_n(t)\}$ is called uniformly bounded if $\exists N>0$ such that

$$
|g_n(t)|\leqslant N,\qquad\forall n\quad\forall t\in[\alpha,\beta].
$$

**Definition 1.4.3.** A sequence of functions $\{g_n(t)\}$ is called equicontinuous if $\forall\varepsilon>0$ $\exists\delta>0$ such that $\forall n$ $\forall t,t'\in[\alpha,\beta]$

$$
|t-t'|<\delta\ \Rightarrow\ |g_n(t)-g_n(t')|\leqslant\varepsilon.
$$

---

## Slide 14 — Uniform boundedness and equicontinuity ^s14

![[Lec05.pdf#page=14&height=400]]

*Section: Chapter 1. First-order ODEs / §4. Peano's theorem. Page type: Typeset slide.*

**Lemma 1.4.4 (Arzelà–Ascoli lemma).** If a sequence of functions $\{g_n(t)\}$ is uniformly bounded and equicontinuous on $[\alpha,\beta]$, then $\exists$ a subsequence $\{g_{n_p}(t)\}$ that converges uniformly on $[\alpha,\beta]$.

---

## Slide 15 — Uniform boundedness and equicontinuity ^s15

![[Lec05.pdf#page=15&height=400]]

*Section: Chapter 1. First-order ODEs / §4. Peano's theorem. Page type: Typeset slide.*

Now for every $n\in\mathbb{N}$ we build on $[t_0,t_0+h]$ Euler polygons $g_n(t)$ such that
$$|g_n'(t)-f(t,g_n(t))|<\frac1n.$$

**Lemma 1.4.5.** The constructed sequence of Euler polygons $\{g_n(t)\}$ is uniformly bounded and equicontinuous on $[t_0,t_0+h]$.

By the Arzelà–Ascoli lemma the sequence of Euler polygons $\{g_n(t)\}$ has a uniformly convergent subsequence $\{g_{n_p}(t)\}$: $g_{n_p}(t)\rightrightarrows\varphi(t)$, $n\to\infty$, $t\in[t_0,t_0+h]$.

---

## Slide 16 — Proof of Lemma 1.4.5 — uniform boundedness and continuity (board) ^s16

![[Lec05.pdf#page=16&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (of Lemma 1.4.5).** $\{g_n(t)\}$ is the sequence of Euler polygons.

1) $(t,g_n(t))\in R$ $\Rightarrow$ $|g_n(t)-x_0|\le b$, since by construction $R=\{|t-t_0|\le a,\;|x-x_0|\le b\}$ $\Rightarrow$ $|g_n(t)|\le|x_0|+b=:N$ $\Rightarrow$ uniform boundedness is proved.

2) Fix $\varepsilon>0$ and consider $\delta=\dfrac{\varepsilon}{M}$. Take $t,t'\in[t_0,t_0+h]$ such that $|t-t'|<\delta$. From $g_n(t)=x_0+\displaystyle\int_{t_0}^{t}g_n'(s)ds$ we get $|g_n(t)-g_n(t')|=\left|\displaystyle\int_{t}^{t'}g_n'(s)ds\right|\le M|t-t'|\le M\delta=\varepsilon$ $\Rightarrow$ equicontinuity is proved.

> [!warning] ⟦F-L05P16⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---

## Slide 17 — Continuation of the proof of Peano's theorem — the limit function (board) ^s17

![[Lec05.pdf#page=17&height=400]]

*Page type: Handwritten board (no text layer).*

**Continuation of the proof of Peano's theorem.** $g_n(t)\rightrightarrows\varphi(t)$ as $n\to\infty$, $t\in[t_0,t_0+h]$ (by the Arzelà–Ascoli theorem).

1) $\varphi\in C$, since $g_n\in C$, and the limit of continuous functions is continuous.

2) $(t,g_n(t))\in R$; fix $t\in[t_0,t_0+h]$; as $n\to\infty$ we get $(t,\varphi(t))$ (uniform continuity implies pointwise). $R$ is closed, $R\subset G$ $\Rightarrow$ $(t,\varphi(t))\in R$ $\Rightarrow$ $(t,\varphi(t))\in G$.

3) $g_n(t)=x_0+\displaystyle\int_{t_0}^{t}g_n'(s)ds$ and $\left|\varphi(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\right|=\left|\varphi(t)-x_0\pm g_n(t)-\int_{t_0}^{t}f(s,\varphi(s))ds\right|$.

> [!warning] ⟦F-L05P17⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---

## Slide 18 — End of the proof of Peano's theorem (board) ^s18

![[Lec05.pdf#page=18&height=400]]

*Page type: Handwritten board (no text layer).*

$\le|\varphi(t)-g_n(t)|+\left|g_n(t)-x_0-\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds\right|$; the first term $\to0$ as $n\to\infty$; we add $\pm\displaystyle\int_{t_0}^{t}f(s,g_n(s))ds$.

Recall that $g_n(t_0)=x_0$ $\forall n$ $\Rightarrow$ $\displaystyle\int_{t_0}^{t}g_n'(s)ds=g_n(t)-g_n(t_0)=g_n(t)-x_0$.

$$\left|\varphi(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\right|\le\underbrace{|\varphi(t)-g_n(t)|}_{\to0}+\underbrace{\left|\int_{t_0}^{t}\bigl(g_n'(t)-f(s,g_n(s))\bigr)ds\right|}_{\to0}+\underbrace{\left|\int_{t_0}^{t}\bigl[f(s,g_n(s))-f(s,\varphi(s))\bigr]ds\right|}_{\to0}.$$

All three terms tend to zero as $n\to\infty$, so $\varphi$ is a solution of the integral equation.

> [!warning] ⟦F-L05P18⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---
