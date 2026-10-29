---
id: picard-limit-solves
type: lemma
aliases: [lema 2.4.5, conclusión de la demostración del teorema de Picard]
tags: [ode/picard]
sources: ["[[Lec09.pdf#page=8]]", "[[Lec09-es#^s8]]", "[[Lec09.pdf#page=9]]", "[[Lec09-es#^s9]]", "[[Lec09.pdf#page=10]]", "[[Lec09-es#^s10]]"]
prereqs: ["[[Lema de la convergencia uniforme de las iteraciones de Picard]]", "[[Lema de las propiedades de las iteraciones de Picard]]", "[[Teorema de las funciones lipschitzianas en compactos]]"]
used_in: ["[[Teorema de Picard]]"]
status: verified
---
# Lema del límite de las iteraciones de Picard

Anotación manuscrita: $\{\varphi_m\}$ converge uniformemente en $[t_0,t_0+h]$ $\Rightarrow$ $\exists\varphi(t)$: $\varphi_m(t)\rightrightarrows\varphi(t)$ en $[t_0,t_0+h]$, $m\mapsto\infty$. ([[Lec09.pdf#page=8|L9, diap. 8]])

> [!theorem] Lema 2.4.5
> La función $\varphi(t)$ es solución de la ecuación integral. ([[Lec09.pdf#page=8|L9, diap. 8]])

^thm

> [!proof]- Demostración (pizarras)
> **1.** $\varphi_m$ son continuas, $\varphi$ es el límite uniforme $\Rightarrow$ $\varphi$ es continua ✓.
>
> **2.** Consideremos $t\in[t_0,t_0+h]$: $(t,\varphi_m(t))\in R$, cuando $m\mapsto\infty$ $\to(t,\varphi(t))$; $R$ es cerrado $\Rightarrow$ $(t,\varphi(t))\in R\subset G$ ✓.
>
> **3.** $\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds$; cuando $m\mapsto\infty$: $\varphi(t)=x_0+\ ?$ Demostremos que $\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds\xrightarrow[m\to\infty]{}\int_{t_0}^{t}f(s,\varphi(s))ds$. ([[Lec09.pdf#page=9|L9, diap. 9]])
>
> Consideremos la diferencia
> $$
> \Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\le\int_{t_0}^{t}|f(s,\varphi_m(s))-f(s,\varphi(s))|ds\le\int_{t_0}^{t}L\,|\varphi_m(s)-\varphi(s)|ds\ \le
> $$
> ($f\in\mathrm{Lip}_{x,loc}(G)$, $(s,\varphi_m(s))\in R\subset G$, $(s,\varphi(s))\in R\subset G$, $R$ es compacto $\Rightarrow$ $|f(s,\varphi_m(s))-f(s,\varphi(s))|\le L|\varphi_m(s)-\varphi(s)|$; $|\varphi_m(s)-\varphi(s)|\le\max_{t\in[t_0,t_0+h]}|\varphi_m(t)-\varphi(t)|$)
> $$
> \le L\max_{t\in[t_0,t_0+h]}|\varphi_m(t)-\varphi(t)|\cdot\underbrace{(t-t_0)}_{\le h}\xrightarrow[m\to\infty]{}0,\quad\text{pues}\ \varphi_m\rightrightarrows\varphi.
> $$
> **¡Y el teorema de Picard queda demostrado!** ☺ ∎ ([[Lec09.pdf#page=10|L9, diap. 10]])

^proof
