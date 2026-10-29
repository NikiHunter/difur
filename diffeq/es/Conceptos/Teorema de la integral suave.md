---
id: smooth-integral-theorem
type: theorem
aliases: [teorema 1.2.4]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=20]]", "[[Lec02-es#^s20]]", "[[Lec02.pdf#page=21]]", "[[Lec02-es#^s21]]", "[[Lec02.pdf#page=22]]", "[[Lec02-es#^s22]]", "[[Lec02.pdf#page=23]]", "[[Lec02-es#^s23]]"]
prereqs: ["[[Integral de una ecuación en forma simétrica]]", "[[Punto singular de una ecuación en forma simétrica]]", "[[Problema de Cauchy para una ecuación en forma simétrica]]"]
used_in: []
status: verified
---
# Teorema de la integral suave

> [!theorem] Teorema 1.2.4
> Sea $u$ una integral suave de la ecuación (1.2.1) y sea $(x_0,y_0)\in G$ un punto no singular.
>
> Entonces la ecuación
> $$
> u(x,y)=u(x_0,y_0)
> $$
> tiene solución y su solución
> - o bien puede escribirse como $y=\varphi(x)$, donde $\varphi$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para la ecuación (1.2.2);
> - o bien puede escribirse como $x=\psi(y)$, donde $\psi$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para la ecuación (1.2.3).
>
> ([[Lec02.pdf#page=20|L2, diap. 20]])

^thm

> [!proof]- Demostración (pizarras)
> Supongamos (para fijar ideas) que $\dfrac{\partial u}{\partial y}(x_0,y_0)\neq0$. Consideremos $F(x,y)=u(x,y)-u(x_0,y_0)$.
>
> **Teorema de la función implícita.** (1) $F\in C^1(V(x_0,y_0))$, (2) $F(x_0,y_0)=0$, (3) $\dfrac{\partial F}{\partial y}(x_0,y_0)\neq0$ $\Rightarrow$ $\exists$ una única $\varphi(x)$: $\varphi\in C^1([a,b])$, $(a,b)\ni x_0$, $\varphi(x_0)=y_0$, $F(x,\varphi(x))=0$. ⟦T-L02P21⟧
>
> Comprobemos las propiedades (1)–(3) para nuestra función $F$: $u$ es una integral suave $\Rightarrow$ $u\in C^1(G)$ $\Rightarrow$ $F(x,y)\in C^1(V(x_0,y_0))$ $\Rightarrow$ (1) ✓; $F(x_0,y_0)=u(x_0,y_0)-u(x_0,y_0)=0$ $\Rightarrow$ (2) ✓; $\dfrac{\partial F}{\partial y}(x_0,y_0)=\dfrac{\partial u}{\partial y}(x_0,y_0)\neq0$ $\Rightarrow$ (3) ✓. ([[Lec02.pdf#page=21|L2, diap. 21]])
>
> $\Rightarrow$ $\exists\,\varphi(x)$: $\varphi(x_0)=y_0$, $\varphi\in C^1([a,b])$, $(a,b)\ni x_0$.
> $$
> u(x,\varphi(x))-u(x_0,y_0)=0\ \Big|\ \frac{d}{dx}
> \qquad\Rightarrow\qquad
> \frac{\partial u}{\partial x}(x,\varphi(x))+\frac{\partial u}{\partial y}(x,\varphi(x))\cdot\frac{d\varphi}{dx}=0.
> $$
> Hay que comprobar que $\dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))}$.
>
> $u$ es una integral $\Rightarrow$ $\begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}=\dfrac{\partial u}{\partial x}n-\dfrac{\partial u}{\partial y}m\equiv0$. ([[Lec02.pdf#page=22|L2, diap. 22]])
>
> $$
> \begin{cases}\dfrac{\partial u}{\partial x}(x,\varphi(x))+\dfrac{\partial u}{\partial y}(x,\varphi(x))\dfrac{d\varphi}{dx}=0\\[2mm] \dfrac{\partial u}{\partial x}n=\dfrac{\partial u}{\partial y}m\end{cases}
> \ \Downarrow\ \
> \frac{\partial u}{\partial x}=\frac{\partial u}{\partial y}\cdot\frac{m}{n}
> $$
> (en esta línea se ha corregido el signo — ⟦T-L02P23⟧)
> $$
> \frac{\partial u}{\partial y}\cdot\frac mn+\frac{\partial u}{\partial y}\cdot\frac{d\varphi}{dx}=0
> \ \Rightarrow\ \underbrace{\frac{\partial u}{\partial y}}_{\neq0}\left(\frac mn+\frac{d\varphi}{dx}\right)=0
> \ \Rightarrow\ \frac{d\varphi}{dx}+\frac{m(x,\varphi(x))}{n(x,\varphi(x))}=0
> \ \Rightarrow\ \frac{d\varphi}{dx}=-\frac{m(x,\varphi(x))}{n(x,\varphi(x))}. \ ∎
> $$
> ([[Lec02.pdf#page=23|L2, diap. 23]])

^proof

> [!warning] ⟦T-L02P21⟧ Lapsus en la hipótesis del teorema de la función implícita (corrección aceptada, marcada)
> En la pizarra la condición (3) está escrita como $\dfrac{\partial F}{\partial y}(x_0,y_0)=0$; en la misma pizarra, al comprobar la condición (3), se obtiene $\dfrac{\partial F}{\partial y}(x_0,y_0)=\dfrac{\partial u}{\partial y}(x_0,y_0)\neq0$ — la condición debe ser «$\neq0$». ([[Lec02.pdf#page=21|L2, diap. 21]])

> [!warning] ⟦T-L02P23⟧ Un signo menos sobrante en la pizarra (corrección aceptada, marcada)
> En la pizarra: $\dfrac{\partial u}{\partial x}=-\dfrac{\partial u}{\partial y}\cdot\dfrac mn$. De $\dfrac{\partial u}{\partial x}n=\dfrac{\partial u}{\partial y}m$ se sigue $\dfrac{\partial u}{\partial x}=\dfrac{\partial u}{\partial y}\cdot\dfrac mn$ sin el signo menos; esa es la versión que se sustituye en la línea siguiente de la misma pizarra. ([[Lec02.pdf#page=23|L2, diap. 23]])

> [!warning] ⟦U-L02P23⟧ Orientación de las páginas y transcripción de la parte 1
> La transcripción de la parte 1 marcaba las páginas 22–23 como invertidas y reconstruía la demostración «por el sentido» (con errores). En la revisión de la etapa 2 ambas páginas se renderizaron con orientación normal; el cálculo de arriba se reescribió a partir de la imagen. Véase [[Registro de incidencias]]. ([[Lec02.pdf#page=23|L2, diap. 23]])
