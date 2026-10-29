---
id: picard-uniform-convergence
type: lemma
aliases: [lema 2.4.4, propiedades de las iteraciones de Picard 3]
tags: [ode/picard]
sources: ["[[Lec09.pdf#page=5]]", "[[Lec09-es#^s5]]", "[[Lec09.pdf#page=6]]", "[[Lec09-es#^s6]]", "[[Lec09.pdf#page=7]]", "[[Lec09-es#^s7]]"]
prereqs: ["[[Lema de la estimación de las iteraciones de Picard]]"]
used_in: ["[[Lema del límite de las iteraciones de Picard]]", "[[Teorema de Picard]]"]
status: verified
---
# Lema de la convergencia uniforme de las iteraciones de Picard

> [!theorem] Lema 2.4.4
> La sucesión $\{\varphi_m(t)\}$ converge uniformemente en $[t_0,t_0+h]$. En otras palabras, $\exists\varphi(t)$ tal que $\forall t\in[t_0,t_0+h]$
> $$
> \varphi_m(t)\rightrightarrows\varphi(t)\quad\text{cuando}\quad m\to\infty.
> $$
> ([[Lec09.pdf#page=5|L9, diap. 5]])

^thm

> [!proof]- Demostración (pizarras)
> Consideremos la serie de funciones $\varphi_0(t)+\displaystyle\sum_{m=1}^{\infty}[\varphi_m(t)-\varphi_{m-1}(t)]$.
>
> Observemos que la suma parcial de la serie tiene la forma $\Sigma_k=\varphi_0(t)+(\varphi_1-\varphi_0)+(\varphi_2-\varphi_1)+\dots+(\varphi_k-\varphi_{k-1})=\varphi_k$. La serie converge $\iff$ converge la sucesión de sumas parciales $\Sigma_k$ $\iff$ $\{\varphi_k\}$ converge.
>
> Aplicamos el criterio de Weierstrass: $\sum\limits_{k=0}^{\infty}g_k(t)$, $|g_k(t)|\le a_k$ y $\sum\limits_{k=0}^{\infty}a_k$ converge $\Rightarrow$ $\sum\limits_{k=0}^{\infty}g_k(t)$ converge.
> $$
> |g_m(t)|=|\varphi_m(t)-\varphi_{m-1}(t)|\underset{\text{lema 2.4.3}}{\le}\frac ML\frac{[L(t-t_0)]^m}{m!}\underset{t\in[t_0,t_0+h]}{\le}\frac ML\frac{(Lh)^m}{m!}=:a_m.
> $$
> ([[Lec09.pdf#page=6|L9, diap. 6]])
> $$
> \sum_{m=1}^{\infty}a_m=\sum_{m=1}^{\infty}\frac ML\frac{(Lh)^m}{m!}=\frac ML\sum_{m=1}^{\infty}\frac{(Lh)^m}{m!}\le\frac ML\sum_{m=0}^{\infty}\frac{(Lh)^m}{m!}=\frac MLe^{Lh}\ \text{— converge}
> $$
> $\Rightarrow$ $\sum\limits_{m=1}^{\infty}(\varphi_m(t)-\varphi_{m-1}(t))$ converge $\Rightarrow$ $\varphi_0(t)+\sum\limits_{m=1}^{\infty}(\varphi_m(t)-\varphi_{m-1}(t))$ converge $\Rightarrow$ $\{\varphi_m\}$ converge.
>
> **¡Y todas las convergencias son uniformes!** ∎ ([[Lec09.pdf#page=7|L9, diap. 7]])

^proof
