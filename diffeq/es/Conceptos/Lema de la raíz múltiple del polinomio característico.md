---
id: multiple-root-lemma
type: lemma
aliases: [lema 3.3.2]
tags: [ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=8]]", "[[Lec13-es#^s8]]", "[[Lec13.pdf#page=9]]", "[[Lec13-es#^s9]]", "[[Lec13.pdf#page=10]]", "[[Lec13-es#^s10]]"]
prereqs: ["[[Polinomio característico]]"]
used_in: ["[[Método de Euler]]"]
status: needs-check
---
# Lema de la raíz múltiple del polinomio característico

> [!theorem] Lema 3.3.2
> $\lambda_0$ es raíz de $p_n(\lambda)$ de multiplicidad $m>1$ $\quad\Rightarrow\quad$ $e^{\lambda t},te^{\lambda t},\dots,t^{m-1}e^{\lambda t}$ son soluciones de la EDLH-$n$ ⟦A-L13P08⟧. ([[Lec13.pdf#page=8|L13, diap. 8]])

^thm

> [!proof]- Demostración (pizarras)
> $$
> \frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}=t^ke^{\lambda t};\qquad
> L(t^ke^{\lambda t})=L\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)=
> \frac{d^n}{dt^n}\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)+a_1\frac{d^{n-1}}{dt^{n-1}}\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)+\dots+a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}=
> $$
> $$
> =\frac{\partial^k}{\partial\lambda^k}\Bigl(\frac{d^n(e^{\lambda t})}{dt^n}\Bigr)+a_1\frac{\partial^k}{\partial\lambda^k}\Bigl(\frac{d^{n-1}(e^{\lambda t})}{dt^{n-1}}\Bigr)+\dots+a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}
> =\frac{\partial^k}{\partial\lambda^k}\bigl[L(e^{\lambda t})\bigr]=\frac{\partial^k}{\partial\lambda^k}\bigl(e^{\lambda t}\cdot p_n(\lambda)\bigr)
> $$
> (los coeficientes $a_1,\dots,a_n$ se introducen bajo el signo $\partial^k/\partial\lambda^k$). Recordemos la fórmula de Leibniz para la derivada $k$-ésima del producto de dos funciones:
> $$
> (u\cdot v)^{(k)}=\sum_{i=0}^{k}C_k^iu^{(i)}v^{(k-i)}=\sum_{i=0}^{k}\frac{k!}{i!(k-i)!}u^{(i)}v^{(k-i)}.
> $$
> ([[Lec13.pdf#page=9|L13, diap. 9]])
>
> Ejemplo: $k=1$: $(u\cdot v)'=\sum_{i=0}^{1}C_1^iu^{(i)}v^{(1-i)}=C_1^0u\cdot v'+C_1^1u'\cdot v=uv'+u'v$.
> $$
> L(t^ke^{\lambda t})=\sum_{i=0}^{k}C_k^i\,(p_n(\lambda))^{(i)}\cdot\frac{\partial^{(k-i)}}{\partial\lambda^{(k-i)}}(e^{\lambda t}),\qquad p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n.
> $$
> Por hipótesis $\lambda_0$ es raíz de $p_n(\lambda)$ de multiplicidad $m>1$ $\Rightarrow$ si $k\le m-1$ y $\lambda=\lambda_0$: $p_n(\lambda_0)=p_n'(\lambda_0)=\dots=p_n^{(m-1)}(\lambda_0)=0$ $\Rightarrow$ para $k\le m-1$ $L(t^ke^{\lambda t})=0$. ∎ ([[Lec13.pdf#page=10|L13, diap. 10]])

^proof

> [!warning] ⟦A-L13P08⟧ Índice de la raíz (abierto)
> En el enunciado la raíz es $\lambda_0$, pero las funciones están escritas con $\lambda$; según la demostración (última línea: $\lambda=\lambda_0$) se trata de $e^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}$. ([[Lec13.pdf#page=8|L13, diap. 8]], [[Lec13.pdf#page=10|diap. 10]])
