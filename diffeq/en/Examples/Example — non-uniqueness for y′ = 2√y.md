---
id: example-nonuniqueness-sqrt
type: example
aliases: ["y' = 2√y", example of non-uniqueness]
tags: [ode/first-order]
sources: ["[[Lec01.pdf#page=13]]", "[[Lec01-en#^s13]]"]
prereqs: ["[[Uniqueness point]]", "[[Uniqueness theorem for first-order ODEs]]"]
used_in: []
status: needs-check
---
# Example — non-uniqueness for y′ = 2√y

> [!example] Example (board)
> $f(x,y)=2\sqrt{y}$, $y'=2\sqrt{y}$, $f\in C(\mathbb{R}^2_x\times\mathbb{R}^2_{\ge0,y})$ ⟦A-L01P13⟧.
> $$
> y_1(x)=0,\ x\in\mathbb{R};\qquad y_2(x)=(x-c)^2,\ x\in(c,+\infty);\qquad
> y_3(x)=\begin{cases}0,&x\le0,\\ x^2,&x>0.\end{cases}
> $$
> $(x^0,y^0)=(0,0)$ **is not a uniqueness point**.
>
> $f(x,y)=2\sqrt{y}\ \Rightarrow\ \dfrac{\partial f}{\partial y}=\dfrac{1}{\sqrt{y}}$ is discontinuous at $y=0$! ([[Lec01.pdf#page=13|L1, sl. 13]])

^example

In the figure on the board: $y_1$ is the axis $Ox$, $y_2$ is a parabola starting at the point $c$, $y_3$ is zero to the left of zero and a parabola to the right; the curves $y_1$ and $y_3$ both pass through $(0,0)$. ([[Lec01.pdf#page=13|L1, sl. 13]])

> [!warning] ⟦A-L01P13⟧ The exponents of $\mathbb{R}$ in the continuity condition for $f$ are handwritten and illegible; written as in the part 1 transcription. ([[Lec01.pdf#page=13|L1, sl. 13]])
