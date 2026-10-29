---
id: equivalent-integral-equation-lemma
type: lemma
aliases: [lema 1.4.1, ecuación integral equivalente]
tags: [ode/peano]
sources: ["[[Lec04.pdf#page=7]]", "[[Lec04-es#^s7]]", "[[Lec04.pdf#page=9]]", "[[Lec04-es#^s9]]", "[[Lec04.pdf#page=10]]", "[[Lec04-es#^s10]]", "[[Lec04.pdf#page=11]]", "[[Lec04-es#^s11]]", "[[Lec05.pdf#page=5]]", "[[Lec05-es#^s5]]"]
prereqs: ["[[Solución de la ecuación integral]]", "[[Problema de Cauchy]]"]
used_in: ["[[Lema de las ecuaciones integrales equivalentes para sistemas]]", "[[Teorema de Peano]]"]
status: verified
---
# Lema de la ecuación integral equivalente

La ecuación $\dfrac{dx}{dt}=f(t,x)$, $f\in C(G)$, $G\subset\mathbb{R}^2_{t,x}$ (1.4.1). ([[Lec04.pdf#page=7|L4, diap. 7]])

> [!theorem] Lema 1.4.1 (de la ecuación integral equivalente)
> $\varphi(t)$ es solución del problema de Cauchy para la ecuación (1.4.1) con datos iniciales $(t_0,x_0)$
> $$
> \Leftrightarrow
> $$
> $\varphi(t)$ es solución de la ecuación integral (1.4.2). ([[Lec04.pdf#page=9|L4, diap. 9]])

^thm

> [!proof]- Demostración (pizarras)
> **(N)** $\varphi(t)$ es solución de la ecuación $\dfrac{dx}{dt}=f(t,x)$ en $(a,b)$ $\Rightarrow$
> 1. $\exists\,\varphi'$ $\forall t\in(a,b)$;
> 2. $(t,\varphi(t))\in G$ $\forall t\in(a,b)$;
> 3. $\varphi'(t)=f(t,\varphi(t))$ $\forall t\in(a,b)$
> $$
> \Downarrow\qquad\underbrace{\int_{t_0}^{t}\varphi'(s)ds}_{\varphi(t)-\varphi(t_0)}=\int_{t_0}^{t}f(s,\varphi(s))ds\ \Rightarrow\ \varphi(t)=\varphi(t_0)+\int_{t_0}^{t}f(s,\varphi(s))ds.
> $$
> ([[Lec04.pdf#page=10|L4, diap. 10]])
>
> **(S)** $\varphi(t)$ es solución de la ecuación integral $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds$ $\Downarrow$
> 1. $f\in C(G)$ $\Rightarrow$ $\varphi\in C^1(G)$ $\Rightarrow$ $\exists\,\varphi'$ ⟦F-L04P11⟧;
> 2. $(t,\varphi(t))\in G$;
> 3. $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds\ \Big|\ \dfrac{d}{dt}$ $\Rightarrow$ $\varphi'(t)=f(t,\varphi(t))$. ∎
>
> ([[Lec04.pdf#page=11|L4, diap. 11]])

^proof

> [!warning] ⟦F-L04P11⟧ Clase de regularidad en el punto 1
> En la pizarra está escrito claramente $\varphi\in C^1(G)$ (así se lee en la imagen). Como $\varphi$ es función de $t$, se refiere a la regularidad en el intervalo $(a,b)$. Se transcribe como en la pizarra. ([[Lec04.pdf#page=11|L4, diap. 11]])

El lema reduce el [[Teorema de Peano|teorema de Peano]] a la existencia de una solución de la ecuación integral. ([[Lec05.pdf#page=5|L5, diap. 5]])
