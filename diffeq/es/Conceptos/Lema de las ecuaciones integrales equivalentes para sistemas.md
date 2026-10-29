---
id: equivalent-integral-equations-systems
type: lemma
aliases: [lema 2.4.1]
tags: [ode/picard]
sources: ["[[Lec08.pdf#page=5]]", "[[Lec08-es#^s5]]"]
prereqs: ["[[Problema de Cauchy para un sistema normal]]", "[[Lema de la ecuación integral equivalente]]", "[[Continuidad, derivabilidad e integrabilidad de funciones vectoriales]]"]
used_in: ["[[Condiciones necesarias y suficientes para prolongar una solución]]", "[[Iteraciones de Picard]]", "[[Teorema de Picard]]", "[[Teorema de unicidad]]"]
status: verified
---
# Lema de las ecuaciones integrales equivalentes para sistemas

> [!theorem] Lema 2.4.1 (de las ecuaciones integrales equivalentes)
> $\varphi(t)$ es solución del problema de Cauchy para el sistema normal $\dfrac{dx}{dt}=f(t,x)$ con datos iniciales $(t_0,x_0)$
> $$
> \Leftrightarrow
> $$
> $\varphi(t)$ es solución de la ecuación integral
> $$
> \varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds.
> $$
> Anotación manuscrita: $f(t,x_1,\dots,x_n)=(f_1,\dots,f_n)^T$, $\int_{t_0}^tf\,ds=\bigl(\int_{t_0}^tf_1ds,\dots,\int_{t_0}^tf_nds\bigr)^T$. ([[Lec08.pdf#page=5|L8, diap. 5]])

^thm

> [!gap] La demostración del lema 2.4.1 no se da en las diapositivas
> Para una ecuación escalar el mismo enunciado se demuestra en el [[Lema de la ecuación integral equivalente|lema 1.4.1]]; para sistemas las diapositivas no dan una demostración aparte.
