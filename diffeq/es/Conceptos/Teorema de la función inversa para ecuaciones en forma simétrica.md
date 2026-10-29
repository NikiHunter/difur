---
id: symmetric-form-inverse
type: theorem
aliases: [teorema 1.2.2]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=12]]", "[[Lec02-es#^s12]]", "[[Lec02.pdf#page=13]]", "[[Lec02-es#^s13]]", "[[Lec02.pdf#page=14]]", "[[Lec02-es#^s14]]"]
prereqs: ["[[Problema de Cauchy para una ecuación en forma simétrica]]"]
used_in: []
status: verified
---
# Teorema de la función inversa para ecuaciones en forma simétrica

> [!theorem] Teorema 1.2.2
> Sea $m,n\in C(G)$, sea $(x_0,y_0)\in G$ y sea
> $$
> m(x_0,y_0)\cdot n(x_0,y_0)\neq0.
> $$
> Supongamos además que $y=\varphi(x)$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para la ecuación (1.2.2).
>
> Entonces $x=\varphi^{-1}(y)$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para la ecuación (1.2.3) en algún intervalo que contiene $y_0$. ([[Lec02.pdf#page=12|L2, diap. 12]])

^thm

> [!proof]- Demostración (pizarras)
> $m,n\in C(G)$, $m(x_0,y_0)\cdot n(x_0,y_0)\neq0$ $\Rightarrow$ (teorema de conservación del signo de una función continua) $\exists\,U(x_0,y_0)\subset G$: $m(x,y)\cdot n(x,y)\neq0$ $\forall(x,y)\in U(x_0,y_0)$.
>
> Por hipótesis $\varphi$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para (1.2.2) $\Rightarrow$
> $$
> \begin{cases}\varphi\ \text{está definida en}\ (a,b)\ni x_0,\\ \exists\,\varphi'\ \text{en}\ (a,b),\\ \dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))},\\ \varphi(x_0)=y_0.\end{cases}
> $$
> ([[Lec02.pdf#page=13|L2, diap. 13]])
>
> $m(x,y)\cdot n(x,y)\neq0$ $\forall(x,y)\in U(x_0,y_0)$ $\Rightarrow$ $-\dfrac{m(x,y)}{n(x,y)}\neq0$ $\forall(x,y)\in U(x_0,y_0)$
> $\Rightarrow$ $\varphi'=\dfrac{d\varphi}{dx}=-\dfrac{m(x,y)}{n(x,y)}\neq0$ en algún intervalo $(a,b)\ni x_0$; $\varphi'\in C([a,b])$
> $\Rightarrow$ $\varphi$ es estrictamente monótona en $(a,b)\ni x_0$
> $\Rightarrow$ $\exists\,\varphi^{-1}=\varphi^{-1}(y)$ en $(\alpha,\beta)\ni y_0$ $\Rightarrow$ $\varphi^{-1}\in C([\alpha,\beta])$;
> $$
> \frac{d}{dy}\varphi^{-1}(y)=\frac{1}{\varphi'(x)}=\frac{1}{\varphi'(\varphi^{-1}(y))}=-\frac{n(\varphi^{-1}(y),y)}{m(\varphi^{-1}(y),y)};
> $$
> $\varphi(x_0)=\varphi(\varphi^{-1}(y_0))=y_0$ $\Rightarrow$ $x_0=\varphi^{-1}(y_0)$ ⟦T-L02P14⟧. ∎ ([[Lec02.pdf#page=14|L2, diap. 14]])

^proof

> [!warning] ⟦T-L02P14⟧ Lapsus en la pizarra (corrección aceptada, marcada)
> En la última línea de la pizarra pone $x_0=\varphi^{-1}(x_0)$; por la igualdad anterior $\varphi(\varphi^{-1}(y_0))=y_0$ debería ser $x_0=\varphi^{-1}(y_0)$. ([[Lec02.pdf#page=14|L2, diap. 14]])

![[Lec02_с13_график.png]]
