---
id: picard-iterations-properties
type: lemma
aliases: [lema 2.4.2, propiedades de las iteraciones de Picard 1]
tags: [ode/picard]
sources: ["[[Lec08.pdf#page=8]]", "[[Lec08-es#^s8]]", "[[Lec08.pdf#page=9]]", "[[Lec08-es#^s9]]", "[[Lec08.pdf#page=10]]", "[[Lec08-es#^s10]]"]
prereqs: ["[[Iteraciones de Picard]]"]
used_in: ["[[Lema del límite de las iteraciones de Picard]]", "[[Lema de la estimación de las iteraciones de Picard]]", "[[Teorema de Picard]]"]
status: verified
---
# Lema de las propiedades de las iteraciones de Picard

> [!theorem] Lema 2.4.2
> Todas las iteraciones de Picard $\varphi_m$ están definidas y son continuas en $[t_0,t_0+h]$ y
> $$
> (t,\varphi_m(t))\in R,\qquad\forall m\geqslant0,\qquad\forall t\in[t_0,t_0+h].
> $$
> ([[Lec08.pdf#page=8|L8, diap. 8]])

^thm

> [!proof]- Demostración (pizarras) — inducción sobre $m$
> **Base:** $m=0$. $\varphi_0(t)\equiv x_0$ es una función constante, continua y definida en todo $R$; $(t_0,\varphi(t_0))=(t_0,x_0)\in R$ ✓.
>
> **Hipótesis de inducción:** el enunciado del lema se cumple para $\varphi_0,\varphi_1,\varphi_2,\dots,\varphi_m$.
>
> **Paso de inducción:** $m\mapsto m+1$: $\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds$.
> $(s,\varphi_m(s))\in R\subset G$ $\Rightarrow$ $f(s,\varphi_m(s))$ está definida; $\varphi_m$, $f$ son continuas $\Rightarrow$ $f(s,\varphi_m(s))$ es continua $\Rightarrow$ $\int_{t_0}^tf(s,\varphi_m(s))ds$ está definida y es continua $\Rightarrow$ $\varphi_{m+1}$ está definida y es continua.
> $$
> (t,\varphi_{m+1}(t))\overset{?}{\in}R=\{(t,x)\in G:|t-t_0|\le a,\ |x-x_0|\le b\}
> $$
> ([[Lec08.pdf#page=9|L8, diap. 9]])
>
> $t\in[t_0,t_0+h]$ $\Rightarrow$ $|t-t_0|\le h\le a$;
> $$
> |\varphi_{m+1}(t)-x_0|=\Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds\Bigr|\le\int_{t_0}^{t}\underbrace{|f(s,\varphi_m(s))|}_{\le M}ds\le\int_{t_0}^{t}M\,ds=M|t-t_0|\le M\cdot h\le b
> $$
> (pues $t\in[t_0,t_0+h]$; la última desigualdad, por la elección de $h$). ∎ ([[Lec08.pdf#page=10|L8, diap. 10]])

^proof
