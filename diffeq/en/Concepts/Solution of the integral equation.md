---
id: integral-equation-solution
type: definition
aliases: [integral equation (1.4.2), Definition 1.4.1]
tags: [ode/peano]
sources: ["[[Lec04.pdf#page=8]]", "[[Lec04-en#^s8]]", "[[Lec04.pdf#page=10]]", "[[Lec04-en#^s10]]", "[[Lec04.pdf#page=11]]", "[[Lec04-en#^s11]]"]
prereqs: ["[[Cauchy problem]]"]
used_in: ["[[Lemma on the equivalent integral equation]]"]
status: verified
---
# Solution of the integral equation

$$
\varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds \qquad (1.4.2)
$$
— on the typeset slide the integrand is printed as $f(x,\varphi(s))$ ⟦F-L04P08⟧. ([[Lec04.pdf#page=8|L4, sl. 8]])

> [!definition] Definition 1.4.1
> A function $\varphi=\varphi(t)$ is called a **solution of the integral equation (1.4.2) on $(a,b)$** if
> - $\varphi\in C(a,b)$;
> - $(t,\varphi(t))\in G$, $t\in(a,b)$;
> - $\forall t\in(a,b)$ equality (1.4.2) holds.
>
> ([[Lec04.pdf#page=8|L4, sl. 8]])

^def

> [!warning] ⟦F-L04P08⟧ Misprint on the slide: $f(x,\varphi(s))$ (fix adopted, marked)
> Checking against the image showed that $f(x,\varphi(s))$ is printed on the slide itself and is not just garbled in the text layer. On the boards ([[Lec04.pdf#page=10|L4, sl. 10]], [[Lec04.pdf#page=11|sl. 11]]) and in the proof of Peano's theorem it is $f(s,\varphi(s))$ everywhere; that notation is used here. ([[Lec04.pdf#page=8|L4, sl. 8]])
