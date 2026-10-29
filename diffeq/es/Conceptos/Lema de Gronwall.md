---
id: gronwall-lemma
type: lemma
aliases: [lema 2.5.1, desigualdad de Gronwall, lema de Grönwall]
tags: [ode/uniqueness]
sources: ["[[Lec09.pdf#page=12]]", "[[Lec09-es#^s12]]", "[[Lec09.pdf#page=13]]", "[[Lec09-es#^s13]]", "[[Lec09.pdf#page=14]]", "[[Lec09-es#^s14]]"]
prereqs: []
used_in: ["[[Teorema de unicidad]]"]
status: verified
---
# Lema de Gronwall

> [!theorem] Lema 2.5.1 (de Gronwall)
> Sea una función $u(t)$ continua en $(a,b)$ y supongamos que existen $t_0\in(a,b)$ y constantes $\lambda,\mu\geqslant0$ tales que
> $$
> 0\leqslant u(t)\leqslant\lambda+\mu\Bigl|\int_{t_0}^{t}u(s)ds\Bigr|.
> $$
> Entonces se cumple la estimación
> $$
> u(t)\leqslant\lambda e^{\mu|t-t_0|}.
> $$
> ([[Lec09.pdf#page=12|L9, diap. 12]])

^thm

> [!proof]- Demostración (pizarras)
> Para no lidiar con los módulos, consideremos $t\ge t_0$ $\Rightarrow$ $t\in[t_0,b)$:
> $$
> 0\le u(t)\le\boxed{\lambda+\mu\int_{t_0}^{t}u(s)ds}=:\mathcal F(t)\qquad\Bigl(\int_{t_0}^tu(s)ds=U(t)-U(t_0),\ U'(t)=u(t)\Bigr).
> $$
> $\mathcal F\in C^1$ (continuamente derivable);
> $$
> \mathcal F'(t)=\mu\cdot\Bigl(\int_{t_0}^{t}u(s)ds\Bigr)'_t=\mu\cdot u(t)\le\mu\cdot\mathcal F(t)\ \Rightarrow\ \mathcal F'(t)-\mu\mathcal F(t)\le0\ \Big|\cdot e^{-\mu(t-t_0)}
> $$
> $$
> \underbrace{e^{-\mu(t-t_0)}\bigl(\mathcal F'(t)-\mu\mathcal F(t)\bigr)}_{\frac{d}{dt}\left(e^{-\mu(t-t_0)}\mathcal F(t)\right)}\le0
> $$
> $\Rightarrow$ Una conclusión profunda $\Rightarrow$ ¡la función $e^{-\mu(t-t_0)}\mathcal F(t)$ no crece! ([[Lec09.pdf#page=13|L9, diap. 13]])
>
> Como $t\ge t_0$, por no ser creciente $e^{-\mu(t-t_0)}\mathcal F(t)\le e^{-\mu(t_0-t_0)}\mathcal F(t_0)=\mathcal F(t_0)$;
> $$
> e^{-\mu(t-t_0)}\mathcal F(t)\le\mathcal F(t_0)\ \Big|\,e^{\mu(t-t_0)}\ \Rightarrow\ \mathcal F(t)\le e^{\mu(t-t_0)}\cdot\mathcal F(t_0),\quad\mathcal F(t_0)=\lambda\ \text{(por definición)}\ \Rightarrow\ \mathcal F(t)\le\lambda e^{\mu(t-t_0)}.
> $$
> Recordemos que $0\le u(t)\le\mathcal F(t)\le\lambda e^{\mu(t-t_0)}$. El caso $t\le t_0$ se trata de forma análoga. ∎ ([[Lec09.pdf#page=14|L9, diap. 14]])

^proof

> [!theorem] Corolario
> $\lambda\equiv0$, $0\le u(t)\le\mu\Bigl|\displaystyle\int_{t_0}^{t}u(s)ds\Bigr|$ $\Rightarrow$ $u(t)\equiv0$. ([[Lec09.pdf#page=14|L9, diap. 14]])

^cor
