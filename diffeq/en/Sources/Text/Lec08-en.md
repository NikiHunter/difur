---
title: "Lecture 8"
lecture: 8
date: 2025-10-23
source: "[[Lec08.pdf]]"
pdf_pages: 13
printed_slides: 7
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-1]
---

# Lecture 8 — Picard's theorem: the equivalent integral equation, Picard approximations, factorial estimates

> [!info] Source and numbering
> File `Источники/PDF/Lec08.pdf`, **13 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> The footer of the typeset slides shows “7” — this is a counter of typeset slides; the handwritten boards are inserted between them and have no numbering of their own, so the counter does not match the number of PDF pages (13).
> Date on the title slide: 2025-10-23. See also [[Source manifest|MANIFEST]] and [[Issues register]].

> [!warning] How to read the formulas
> The text layer of the PDF uses Computer Modern fonts, so mathematical symbols are extracted with distortions. All formulas marked `⟦F-…⟧` were restored from the visual rendering of the page and need to be checked against the embedded PDF. The handwritten boards were transcribed by hand.

---

## Slide 1 — Differential equations ^s1

![[Lec08.pdf#page=1&height=400]]

*Page type: Typeset slide.*

lecture 8 October 23, 2025

---

## Slide 2 — Quote of the day: ^s2

![[Lec08.pdf#page=2&height=400]]

*Page type: Typeset slide.*

**TYPICAL METHODS OF PROOF**

**Proof by intimidation:** “As is easy to see, [parody formula] for $[H]W\setminus\ldots$”.

> [!warning] ⟦F-L08P02⟧ The joke formula in the quotation is typeset in rare mathematical fonts (CM/MSAM) and cannot be restored from the text layer. Below is the literal output of the extractor; see the embedded PDF for the exact form.

```text
\left| ⊕  \in _S
K\mathbb{F}\alpha (^i) ^i \in U
||| \preceq \preceq ^1 при [H]W \setminus \mathbb{F}\alpha (\mathbb{N}) \not= .
```

**Proof by obfuscation:** This statement is a reformulation of Proposition 5.3.18, which follows from Theorem 7.1.24, based on Lemma 2.4.14, which is a consequence of Theorem 7.1.24 and Proposition 5.3.18.

**Proof by authority:** Obviously.

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec08.pdf#page=3&height=400]]

*Page type: Typeset slide.*

We state Picard's theorem and begin to prove it.

---

## Slide 4 — §4. Picard's theorem ^s4

![[Lec08.pdf#page=4&height=400]]

*Section: Chapter 2. Systems of DEs / §4. Picard's theorem. Page type: Typeset slide.*

$$
\frac{dx}{dt}=f(t,x),\qquad f:G\subset\mathbb{R}^{n+1}_{t,x}\to\mathbb{R}^n
$$

**Theorem 2.4.1 (Picard).** Let $f\in C(G)$, $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$.

Then for $\forall(t_0,x_0)\in G$ there exists a solution of the Cauchy problem for the normal system

$$
\frac{dx}{dt}=f(t,x)
$$

with initial data $(t_0,x_0)$.

---

## Slide 5 — Equivalent integral equations ^s5

![[Lec08.pdf#page=5&height=400]]

*Section: Chapter 2. Systems of DEs / §4. Picard's theorem. Page type: Typeset slide.*

**Lemma 2.4.1 (on equivalent integral equations).** $\varphi(t)$ is a solution of the Cauchy problem for the normal system
$$\frac{dx}{dt}=f(t,x)$$
with initial data $(t_0,x_0)$ $\Longleftrightarrow$ $\varphi(t)$ is a solution of the integral equation
$$\varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds.$$

---

## Slide 6 — Proof of Picard's theorem — the rectangle and h (board) ^s6

![[Lec08.pdf#page=6&height=400]]

*Page type: Handwritten board (no text layer).*

**Figure (extracted):** ![[Lec08_с06_прямоугольник_R.png]]

**Proof (Picard's theorem).** $G$ is an open set $\Rightarrow$ $\exists\,a,b>0$: $R=\{(t,x):|t-t_0|<a,\;|x-x_0|<b\}\subset G$ (figure: $R$ inside $G$ with the point $(t_0,x_0)$).

By construction $R$ is closed and bounded $\Rightarrow$ $R$ is compact. $f\in C(G)$ by assumption $\Rightarrow$ $\exists\,M>0$: $\max\limits_{(t,x)\in R}|f(t,x)|\le M$.

$\Rightarrow$ $\exists\,h:=\min\left\{a,\dfrac{b}{M}\right\}$ $\Rightarrow$ $[t_0-h,t_0+h]$ is a Peano interval. More precisely, we will work with $[t_0,t_0+h]$.

---

## Slide 7 — Picard approximations (board) ^s7

![[Lec08.pdf#page=7&height=400]]

*Page type: Handwritten board (no text layer).*

We construct the sequence of Picard approximations $\varphi_0(t),\varphi_1(t),\varphi_2(t),\dots,\varphi_m(t),\dots$
$$\varphi_0(t)\equiv x_0,\qquad\varphi_{m+1}(t):=x_0+\int_{t_0}^{t}f(s,\varphi_m(s))ds,\quad\forall m\ge0,\quad\forall t\in[t_0,t_0+h].$$

$\Rightarrow\exists\,\{\varphi_m(t)\}$, $m\ge0$.

---

## Slide 8 — Properties of Picard approximations-1 ^s8

![[Lec08.pdf#page=8&height=400]]

*Section: Chapter 2. Systems of DEs / §4. Picard's theorem. Page type: Typeset slide.*

**Lemma 2.4.2.** All Picard approximations $\varphi_m$ are defined and continuous on $[t_0,t_0+h]$ and

$$
(t,\varphi_m(t))\in R,\qquad\forall m\geqslant0,\qquad\forall t\in[t_0,t_0+h].
$$

---

## Slide 9 — Proof of Lemma 2.4.2, induction (board) ^s9

![[Lec08.pdf#page=9&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Lemma 2.4.2)** — mathematical induction on $m$. **Base:** $m=0$: $\varphi_0(t)\equiv x_0$ is a constant, continuous function defined everywhere in $R$; $(t_0,\varphi(t_0))=(t_0,x_0)\in R$ ✓.

**Induction hypothesis:** the statement of the lemma holds for $\varphi_0,\varphi_1,\varphi_2,\dots,\varphi_m$.

**Induction step:** $m\mapsto m+1$: $\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds$. $(s,\varphi_m(s))\in R\subset G$ $\Rightarrow$ $f(s,\varphi_m(s))$ is defined; $\varphi_m$ is continuous $\Rightarrow$ $f(s,\varphi_m(s))$ is continuous $\Rightarrow$ the integral is defined and continuous $\Rightarrow$ $\varphi_{m+1}$ is defined and continuous. It remains to check $(t,\varphi_{m+1}(t))\in R=\{(t,x)\in G:|t-t_0|<a,\;|x-x_0|<b\}$ (the board has a “?” sign).

---

## Slide 10 — Proof of Lemma 2.4.2, the estimate (board) ^s10

![[Lec08.pdf#page=10&height=400]]

*Page type: Handwritten board (no text layer).*

$t\in[t_0,t_0+h]$ $\Rightarrow$ $|t-t_0|<h\le a$.
$$|\varphi_{m+1}(t)-x_0|=\left|\int_{t_0}^{t}f(s,\varphi_m(s))ds\right|\le\int_{t_0}^{t}\underbrace{|f(s,\varphi_m(s))|}_{\le M}ds\le\int_{t_0}^{t}M\,ds=M|t-t_0|\le M\cdot h\le b$$

by the choice of $h$, $t\in[t_0,t_0+h]$. Thus $(t,\varphi_{m+1}(t))\in R$ ✓.

> [!warning] ⟦F-L08P10⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---

## Slide 11 — Properties of Picard approximations-2 ^s11

![[Lec08.pdf#page=11&height=400]]

*Section: Chapter 2. Systems of DEs / §4. Picard's theorem. Page type: Typeset slide.*

**Lemma 2.4.3.** For all $m=0,1,\dots$ the estimate holds

$$
|\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}\qquad\forall t\in[t_0,t_0+h].
$$

---

## Slide 12 — Proof of Lemma 2.4.3, base and step (board) ^s12

![[Lec08.pdf#page=12&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Lemma 2.4.3)** — mathematical induction on $m$. **Base** $m=0$: $\varphi_0(t)\equiv x_0$, $\varphi_1(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_0(s))ds$;
$$|\varphi_1(t)-\varphi_0(t)|=\left|\int_{t_0}^{t}f(s,\varphi_0(s))ds\right|<M(t-t_0)=\frac{M\cdot L(t-t_0)}{L\cdot1!}\;\checkmark$$

**Induction hypothesis:** the estimate holds for $0,1,\dots,m-1$. **Induction step:** $m-1\mapsto m$:
$$|\varphi_{m+1}(t)-\varphi_m(t)|=\left|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi_{m-1}(s))ds\right|\le\int_{t_0}^{t}\bigl|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))\bigr|ds.$$

$f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$, $(s,\varphi_m(s))\in R\subset G$, $(s,\varphi_{m-1}(s))\in R\subset G$, $R$ is compact $\Rightarrow$ $f\in\mathrm{Lip}_x(K)$ $\Rightarrow$ $\bigl|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))\bigr|\le L|\varphi_m(s)-\varphi_{m-1}(s)|$.

> [!warning] ⟦F-L08P12⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---

## Slide 13 — Proof of Lemma 2.4.3, the factorial estimate (board) ^s13

![[Lec08.pdf#page=13&height=400]]

*Page type: Handwritten board (no text layer).*

$\le\displaystyle\int_{t_0}^{t}L|\varphi_m(s)-\varphi_{m-1}(s)|ds$. By the induction hypothesis $|\varphi_m(s)-\varphi_{m-1}(s)|\le\dfrac{M}{L}\dfrac{[L(s-t_0)]^m}{m!}$, therefore
$$\le\int_{t_0}^{t}L\cdot\frac{M}{L}\frac{[L(s-t_0)]^m}{m!}ds=\frac{M}{L}\cdot\frac{L^{m+1}}{m!}\int_{t_0}^{t}(s-t_0)^m ds=\frac{M}{L}\cdot\frac{L^{m+1}(t-t_0)^{m+1}}{(m+1)!}.$$

---
