---
id: euler-polygon-properties-lemma
type: lemma
aliases: [lema 1.4.2]
tags: [ode/peano]
sources: ["[[Lec05.pdf#page=6]]", "[[Lec05-es#^s6]]", "[[Lec05.pdf#page=8]]", "[[Lec05-es#^s8]]", "[[Lec05.pdf#page=9]]", "[[Lec05-es#^s9]]", "[[Lec05.pdf#page=10]]", "[[Lec05-es#^s10]]"]
prereqs: ["[[Poligonal de Euler]]"]
used_in: ["[[Lema de la desigualdad para poligonales de Euler]]", "[[Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler]]", "[[Teorema de Peano]]"]
status: verified
---
# Lema de las propiedades de las poligonales de Euler

> [!tip] Notación (diapositiva)
> $R:=\{(t,x):|t-t_0|\leqslant a,\ |x-x_0|\leqslant b\}\subset G$; $R$ es un conjunto cerrado y acotado; $f\in C(G)$ $\Rightarrow$ $f\in C(R)$. Denotemos $\max\limits_R|f(t,x)|=M$ y $h=\min\{a,\frac bM\}$ ⟦S-L05P08⟧. ([[Lec05.pdf#page=8|L5, diap. 8]])

> [!theorem] Lema 1.4.2
> Sea $t_0<t_1<\dots<t_k=t_0+h$. Entonces la poligonal de Euler $g(t)$ tiene las propiedades siguientes:
> 1. $g(t)$ está definida en $[t_0,t_0+h]$;
> 2. $(t,g(t))\in R$, $t\in[t_0,t_0+h]$;
> 3. $g(t)=x_0+\displaystyle\int_{t_0}^{t}g'(s)ds$, $t\in[t_0,t_0+h]$.
>
> ([[Lec05.pdf#page=8|L5, diap. 8]])

^thm

> [!proof]- Demostración (pizarras)
> Demostraremos el lema para $[t_0,t_m]$, $m=1,2,\dots,k-1$, y luego haremos inducción sobre $m$.
>
> **Base** ($m=1$): $[t_0,t_1]$ $\Rightarrow$ en $[t_0,t_1]$ $g(t)=x_0+f(t_0,x_0)(t-t_0)$ $\Rightarrow$ $g(t)$ está definida $\Rightarrow$ 1) ✓.
>
> 3) $g'(t)=f(t_0,x_0)$, $t\in[t_0,t_1)$; $x_0+\displaystyle\int_{t_0}^{t}g'(s)ds=x_0+\int_{t_0}^{t}f(t_0,x_0)ds=x_0+f(t_0,x_0)(t-t_0)=g(t)$ ✓.
>
> 2) $(t_0,x_0)\in R$ $\Rightarrow$ $|f(t_0,x_0)|\le M$;
> $$
> |g(t)-x_0|=\Bigl|\int_{t_0}^{t}g'(s)ds\Bigr|=\Bigl|\int_{t_0}^{t}f(t_0,x_0)ds\Bigr|\le|f(t_0,x_0)|\cdot|t-t_0|\le M\cdot h\le M\cdot\frac bM=b;
> $$
> $(t,g(t))$: $|t-t_0|\le h\le a$, $|g(t)-x_0|\le b$ $\Rightarrow$ $(t,g(t))\in R$ ✓. ¡Es decir, la base de inducción ($m=1$) está comprobada! ([[Lec05.pdf#page=9|L5, diap. 9]])
>
> **Hipótesis de inducción:** en los intervalos $[t_0,t_m]$ los tres enunciados del lema están demostrados.
>
> **Paso de inducción:** $[t_0,t_m]\longmapsto[t_0,t_{m+1}]$. $(t_m,g(t_m))\in R\subset G$; $g'(t)=f(t_m,g(t_m))$ $\forall t\in[t_m,t_{m+1})$; el punto 3) se demuestra como en la base.
>
> 2) $(t,g(t))$: $|t-t_0|\le h\le a$; $|g(t)-x_0|=\Bigl|\displaystyle\int_{t_0}^{t}g'(s)ds\Bigr|$. En $[t_0,t]$ para $t\in[t_0,t_{m+1}]$ la función $g'(s)$ es constante a trozos y toma los valores $f(t_0,x_0),\ f(t_1,g(t_1)),\ \dots,\ f(t_m,g(t_m))$ (puntos $\in R$)
> $$
> \Rightarrow\ \Bigl|\int_{t_0}^{t}g'(s)ds\Bigr|\le M(t-t_0)\le Mh\le b.
> $$
> Así, $|t-t_0|\le h\le a$, $|g(t)-x_0|\le Mh\le b$ $\Rightarrow$ $(t,g(t))\in R$. ∎ ([[Lec05.pdf#page=10|L5, diap. 10]])

^proof

> [!warning] ⟦S-L05P08⟧ Errata $b/m$ (corrección aceptada, marcada)
> En la diapositiva impresa aparece $h=\min\{a,\frac bm\}$ con $m$ minúscula, aunque arriba se define $M=\max_R|f|$; en la pizarra ([[Lec05.pdf#page=6|L5, diap. 6]]) y en la estimación $M\cdot h\le M\cdot\frac bM=b$ ([[Lec05.pdf#page=9|diap. 9]]) aparece $\frac bM$. Aquí se usa $h=\min\{a,\frac bM\}$. ([[Lec05.pdf#page=8|L5, diap. 8]])
