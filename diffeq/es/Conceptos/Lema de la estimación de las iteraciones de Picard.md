---
id: picard-iterations-estimate
type: lemma
aliases: [lema 2.4.3, estimación factorial, propiedades de las iteraciones de Picard 2]
tags: [ode/picard]
sources: ["[[Lec08.pdf#page=11]]", "[[Lec08-es#^s11]]", "[[Lec08.pdf#page=12]]", "[[Lec08-es#^s12]]", "[[Lec08.pdf#page=13]]", "[[Lec08-es#^s13]]"]
prereqs: ["[[Lema de las propiedades de las iteraciones de Picard]]", "[[Teorema de las funciones lipschitzianas en compactos]]"]
used_in: ["[[Lema de la convergencia uniforme de las iteraciones de Picard]]", "[[Teorema de Picard]]"]
status: verified
---
# Lema de la estimación de las iteraciones de Picard

> [!theorem] Lema 2.4.3
> Para todo $m=0,1,\dots$ se cumple la estimación
> $$
> |\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}\qquad\forall t\in[t_0,t_0+h].
> $$
> ([[Lec08.pdf#page=11|L8, diap. 11]])

^thm

> [!proof]- Demostración (pizarras) — inducción sobre $m$
> **Base** $m=0$: $\varphi_0(t)\equiv x_0$, $\varphi_1(t)=x_0+\displaystyle\int_{t_0}^tf(s,\varphi_0(s))ds$;
> $$
> |\varphi_1(t)-\varphi_0(t)|=\Bigl|\int_{t_0}^{t}f(s,\varphi_0(s))ds\Bigr|\le M(t-t_0)=\frac{M\cdot L(t-t_0)}{L\cdot1!}\ ✓
> $$
> **Hipótesis de inducción:** la estimación se cumple para $0,1,\dots,m-1$. **Paso de inducción:** $m-1\mapsto m$:
> $$
> |\varphi_{m+1}(t)-\varphi_m(t)|=\Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi_{m-1}(s))ds\Bigr|\le\int_{t_0}^{t}|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))|ds\ \le
> $$
> $f\in\mathrm{Lip}_{x,loc}(G)$, $(s,\varphi_m(s))\in R\subset G$, $(s,\varphi_{m-1}(s))\in R\subset G$, $R$ es compacto $\Rightarrow$ $f\in\mathrm{Lip}_x(K)$ ([[Teorema de las funciones lipschitzianas en compactos|teorema 2.3.2]]) $\Rightarrow$ $|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))|\le L|\varphi_m(s)-\varphi_{m-1}(s)|$. ([[Lec08.pdf#page=12|L8, diap. 12]])
> $$
> \le\int_{t_0}^{t}L|\varphi_m(s)-\varphi_{m-1}(s)|ds\ \le
> $$
> Por la hipótesis de inducción $|\varphi_m(s)-\varphi_{m-1}(s)|\le\dfrac ML\dfrac{[L(s-t_0)]^m}{m!}$:
> $$
> \le\int_{t_0}^{t}L\cdot\frac ML\frac{[L(s-t_0)]^m}{m!}ds=\frac ML\frac{L^{m+1}}{m!}\int_{t_0}^{t}(s-t_0)^mds=\frac ML\frac{L^{m+1}}{m!}\frac{(s-t_0)^{m+1}}{m+1}\Bigg|_{t_0}^{t}=\frac ML\frac{L^{m+1}(t-t_0)^{m+1}}{(m+1)!}.\ ∎
> $$
> ([[Lec08.pdf#page=13|L8, diap. 13]])

^proof
