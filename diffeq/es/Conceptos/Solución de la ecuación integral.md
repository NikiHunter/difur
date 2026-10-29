---
id: integral-equation-solution
type: definition
aliases: [ecuación integral (1.4.2), definición 1.4.1]
tags: [ode/peano]
sources: ["[[Lec04.pdf#page=8]]", "[[Lec04-es#^s8]]", "[[Lec04.pdf#page=10]]", "[[Lec04-es#^s10]]", "[[Lec04.pdf#page=11]]", "[[Lec04-es#^s11]]"]
prereqs: ["[[Problema de Cauchy]]"]
used_in: ["[[Lema de la ecuación integral equivalente]]"]
status: verified
---
# Solución de la ecuación integral

$$
\varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds \qquad (1.4.2)
$$
— en la diapositiva impresa, bajo la integral aparece $f(x,\varphi(s))$ ⟦F-L04P08⟧. ([[Lec04.pdf#page=8|L4, diap. 8]])

> [!definition] Definición 1.4.1
> Una función $\varphi=\varphi(t)$ se llama **solución de la ecuación integral (1.4.2) en $(a,b)$** si
> - $\varphi\in C(a,b)$;
> - $(t,\varphi(t))\in G$, $t\in(a,b)$;
> - $\forall t\in(a,b)$ se cumple la igualdad (1.4.2).
>
> ([[Lec04.pdf#page=8|L4, diap. 8]])

^def

> [!warning] ⟦F-L04P08⟧ Errata en la diapositiva: $f(x,\varphi(s))$ (corrección aceptada, marcada)
> Al cotejar con la imagen se comprobó que $f(x,\varphi(s))$ está impreso en la propia diapositiva y no es solo un error de la capa de texto. En las pizarras ([[Lec04.pdf#page=10|L4, diap. 10]], [[Lec04.pdf#page=11|diap. 11]]) y en la demostración del teorema de Peano aparece siempre $f(s,\varphi(s))$; aquí se usa esa notación. ([[Lec04.pdf#page=8|L4, diap. 8]])
