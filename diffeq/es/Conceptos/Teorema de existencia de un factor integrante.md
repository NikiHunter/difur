---
id: integrating-factor-theorem
type: theorem
aliases: [teorema 1.3.4, factor integrante μ(w)]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=16]]", "[[Lec03-es#^s16]]", "[[Lec03.pdf#page=17]]", "[[Lec03-es#^s17]]", "[[Lec03.pdf#page=18]]", "[[Lec03-es#^s18]]", "[[Lec03.pdf#page=19]]", "[[Lec03-es#^s19]]"]
prereqs: ["[[Factor integrante]]", "[[Criterio de ecuación exacta]]"]
used_in: ["[[Método del factor integrante]]"]
status: verified
---
# Teorema de existencia de un factor integrante

Consideremos un caso particular. Sea la función $w\in C^1(G)$. ([[Lec03.pdf#page=16|L3, diap. 16]])

> [!theorem] Teorema 1.3.4
> Existe un factor integrante $\mu(w(x,y))$
> $$
> \Updownarrow
> $$
> la función
> $$
> \frac{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}
> $$
> depende solo de $w$. ([[Lec03.pdf#page=16|L3, diap. 16]])

^thm

> [!proof]- Demostración (pizarras)
> **(N)** Sea $\exists\,\mu(w)$ un factor integrante $\Rightarrow$ $\mu m\,dx+\mu n\,dy=0$ es una ecuación exacta $\Rightarrow$ $\dfrac{\partial(\mu m)}{\partial y}=\dfrac{\partial(\mu n)}{\partial x}$ $\Rightarrow$
> $$
> \frac{\partial(\mu m)}{\partial y}=\frac{\partial\mu}{\partial y}m+\mu\frac{\partial m}{\partial y}=\frac{d\mu}{dw}\cdot\frac{\partial w}{\partial y}\cdot m+\mu\frac{\partial m}{\partial y},\qquad
> \frac{\partial(\mu n)}{\partial x}=\frac{\partial\mu}{\partial x}n+\mu\frac{\partial n}{\partial x}=\frac{d\mu}{dw}\cdot\frac{\partial w}{\partial x}\cdot n+\mu\frac{\partial n}{\partial x}
> $$
> (aquí $\mu=\mu(w)$, $w=w(x,y)$, $\dfrac{\partial}{\partial y}\mu(w)=\dfrac{d\mu}{dw}\cdot\dfrac{\partial w}{\partial y}$, $\dfrac{\partial}{\partial x}\mu(w)=\dfrac{d\mu}{dw}\cdot\dfrac{\partial w}{\partial x}$)
> $$
> \Rightarrow\ \frac{d\mu}{dw}\Bigl(m\frac{\partial w}{\partial y}-n\frac{\partial w}{\partial x}\Bigr)=\mu\Bigl(\frac{\partial n}{\partial x}-\frac{\partial m}{\partial y}\Bigr).
> $$
> ([[Lec03.pdf#page=17|L3, diap. 17]])
> $$
> \Rightarrow\ \underbrace{\frac1\mu\frac{d\mu}{dw}}_{\text{función de }w}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}
> \ \Rightarrow\ \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}\ \text{también es función de}\ w.
> $$
> **(S)** Sea $\dfrac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}$ una función que depende solo de $w$ $\Rightarrow$ en la pizarra: $\dfrac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}=:f(w)$ ⟦M-L03P18⟧. Afirmamos que $\mu(w)=e^{\int f(w)dw}$.
>
> Comprobemos que $\mu(w)$ es un factor integrante: $\mu(w)\neq0$ (pues definimos $\mu(w)=e^{\int f(w)dw}$) ✓. ([[Lec03.pdf#page=18|L3, diap. 18]])
>
> $\mu(w)\in C^1(G)$, pues $m,n\in C^1(G)$, $w\in C^1(G)$ $\Rightarrow$ $f(w)\in C(G)$ $\Rightarrow$ $\mu(w)\in C^1(G)$ ✓.
>
> Solo queda comprobar que $\dfrac{\partial(\mu m)}{\partial y}=\dfrac{\partial(\mu n)}{\partial x}$ $\iff$ $\dfrac{\partial\mu}{\partial y}m+\mu\dfrac{\partial m}{\partial y}=\dfrac{\partial\mu}{\partial x}n+\mu\dfrac{\partial n}{\partial x}$;
> $$
> \frac{\partial\mu}{\partial y}=\frac{d\mu}{dw}\cdot\frac{\partial w}{\partial y}=\mu(w)f(w)\cdot\frac{\partial w}{\partial y},\qquad
> \frac{d\mu}{dw}=\frac{d\bigl(e^{\int f(w)dw}\bigr)}{dw}=e^{\int f(w)dw}\cdot f(w)=\mu(w)\cdot f(w)
> $$
> $$
> \Rightarrow\ \mu(w)f(w)\frac{\partial w}{\partial y}m+\mu(w)\frac{\partial m}{\partial y}=\mu(w)f(w)\frac{\partial w}{\partial x}n+\mu(w)\frac{\partial n}{\partial x}
> $$
> (el factor $\mu(w)$ está tachado en la pizarra)
> $$
> f(w)\Bigl[m\frac{\partial w}{\partial y}-n\frac{\partial w}{\partial x}\Bigr]=\frac{\partial n}{\partial x}-\frac{\partial m}{\partial y}
> \ \Rightarrow\ f(w)=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}\ ✓ \ ∎
> $$
> ([[Lec03.pdf#page=19|L3, diap. 19]])

^proof

> [!warning] ⟦M-L03P18⟧ En la suficiencia $f(w)$ se define con una fracción «invertida» (corrección aceptada, marcada)
> En la pizarra $f(w)$ se define como $\dfrac{m w_y-n w_x}{n_x-m_y}$ (la función del enunciado), mientras que la comprobación al final de la demostración necesita $f(w)=\dfrac{n_x-m_y}{m w_y-n w_x}$, la fracción inversa. La misma expresión se obtiene en la necesidad ($\frac1\mu\frac{d\mu}{dw}$) y se usa en los casos particulares. **Corrección:** en (S) poner $f(w):=\dfrac{\partial n/\partial x-\partial m/\partial y}{m\,\partial w/\partial y-n\,\partial w/\partial x}$ (es función de $w$ si la fracción del enunciado depende de $w$); entonces $\mu(w)=e^{\int f(w)dw}$ y la comprobación funciona. ([[Lec03.pdf#page=18|L3, diap. 18]], [[Lec03.pdf#page=19|diap. 19]])

> [!warning] ⟦U-L03P17⟧ Orientación de las páginas 17–20 y transcripción de la parte 1
> En la parte 1 las pizarras 17–20 se marcaron como invertidas y su contenido se reconstruyó «por el sentido» (en los casos particulares, con errores en las fracciones). En la revisión de la etapa 2 las páginas se renderizaron con orientación normal; los cálculos de arriba se reescribieron a partir de la imagen. Véase [[Registro de incidencias]]. ([[Lec03.pdf#page=17|L3, diap. 17]])
