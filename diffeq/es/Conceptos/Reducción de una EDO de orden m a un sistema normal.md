---
id: order-m-to-system
type: theorem
aliases: [proposición 2.1.1, relación entre una ED de orden m y un sistema normal]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=7]]", "[[Lec06-es#^s7]]", "[[Lec06.pdf#page=8]]", "[[Lec06-es#^s8]]"]
prereqs: ["[[EDO de orden m]]", "[[Sistema normal]]", "[[Solución de un sistema normal]]"]
used_in: ["[[Teorema de existencia y unicidad para EDL-n]]"]
status: verified
---
# Reducción de una EDO de orden m a un sistema normal

> [!theorem] Proposición 2.1.1
> Toda ED de orden $m$ se reduce a un sistema normal de ED de forma especial. ([[Lec06.pdf#page=7|L6, diap. 7]])

^thm

> [!proof]- Demostración (pizarra)
> Consideremos el sistema normal de ED de la forma siguiente:
> $$
> \begin{cases}\dfrac{dy_1}{dt}=y_2\\ \dfrac{dy_2}{dt}=y_3\\ \dots\dots\dots\\ \dfrac{dy_{m-1}}{dt}=y_m\\ \dfrac{dy_m}{dt}=f(t,y_1,y_2,\dots,y_m)\end{cases}
> \quad\Longleftrightarrow\quad
> \frac{d^mx}{dt^m}=f\Bigl(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}}\Bigr)
> $$
> (en la última ecuación la pizarra tiene $f(t,y_1,y_2,\dots,y_{m-1})$ ⟦T-L06P08⟧).
>
> Sea $x(t)$ una solución de la ED de orden $m$ $\Downarrow$
> $$
> \begin{cases}y_1(t)=x(t)\\ y_2(t)=\dfrac{dx}{dt}\\ \dots\dots\dots\\ y_m(t)=\dfrac{d^{m-1}x}{dt^{m-1}}\end{cases}
> $$
> — una solución del sistema. ∎ ([[Lec06.pdf#page=8|L6, diap. 8]])

^proof

> [!warning] ⟦T-L06P08⟧ El último argumento de la última ecuación del sistema (corrección aceptada, marcada)
> En la pizarra: $\dfrac{dy_m}{dt}=f(t,y_1,y_2,\dots,y_{m-1})$. Para $y_1=x,\dots,y_m=\dfrac{d^{m-1}x}{dt^{m-1}}$ el segundo miembro de la ecuación de orden $m$ depende de $y_1,\dots,y_m$ — debe ser $f(t,y_1,\dots,y_m)$. ([[Lec06.pdf#page=8|L6, diap. 8]])
