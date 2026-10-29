---
id: example-nonuniqueness-sqrt
type: example
aliases: ["y' = 2√y", ejemplo de falta de unicidad]
tags: [ode/first-order]
sources: ["[[Lec01.pdf#page=13]]", "[[Lec01-es#^s13]]"]
prereqs: ["[[Punto de unicidad]]", "[[Teorema de unicidad para EDO de primer orden]]"]
used_in: []
status: needs-check
---
# Ejemplo — falta de unicidad para y′ = 2√y

> [!example] Ejemplo (pizarra)
> $f(x,y)=2\sqrt{y}$, $y'=2\sqrt{y}$, $f\in C(\mathbb{R}^2_x\times\mathbb{R}^2_{\ge0,y})$ ⟦A-L01P13⟧.
> $$
> y_1(x)=0,\ x\in\mathbb{R};\qquad y_2(x)=(x-c)^2,\ x\in(c,+\infty);\qquad
> y_3(x)=\begin{cases}0,&x\le0,\\ x^2,&x>0.\end{cases}
> $$
> $(x^0,y^0)=(0,0)$ **no es un punto de unicidad**.
>
> $f(x,y)=2\sqrt{y}\ \Rightarrow\ \dfrac{\partial f}{\partial y}=\dfrac{1}{\sqrt{y}}$ es discontinua en $y=0$. ([[Lec01.pdf#page=13|L1, diap. 13]])

^example

En la figura de la pizarra: $y_1$ es el eje $Ox$, $y_2$ es una parábola que sale del punto $c$, $y_3$ es cero a la izquierda de cero y una parábola a la derecha; las curvas $y_1$ y $y_3$ pasan ambas por $(0,0)$. ([[Lec01.pdf#page=13|L1, diap. 13]])

> [!warning] ⟦A-L01P13⟧ Los exponentes de $\mathbb{R}$ en la condición de continuidad de $f$ están escritos a mano y son ilegibles; se transcriben como en la parte 1. ([[Lec01.pdf#page=13|L1, diap. 13]])
