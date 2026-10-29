---
id: extension-criterion
type: theorem
aliases: [teorema 2.6.1, condiciones para prolongar una solución más allá de un punto]
tags: [ode/extension]
sources: ["[[Lec10.pdf#page=10]]", "[[Lec10-es#^s10]]", "[[Lec10.pdf#page=11]]", "[[Lec10-es#^s11]]", "[[Lec10.pdf#page=12]]", "[[Lec10-es#^s12]]", "[[Lec10.pdf#page=13]]", "[[Lec10-es#^s13]]", "[[Lec10.pdf#page=14]]", "[[Lec10-es#^s14]]"]
prereqs: ["[[Prolongación de una solución]]", "[[Teorema de Picard]]", "[[Lema de las ecuaciones integrales equivalentes para sistemas]]"]
used_in: []
status: needs-check
---
# Condiciones necesarias y suficientes para prolongar una solución

> [!theorem] Teorema 2.6.1
> Una solución $\varphi(t)$ en $(a,b)$ es prolongable a la derecha más allá del punto $b$ si y solo si
> 1. $\exists\lim\limits_{t\to b-0}\varphi(t)=\beta$,
> 2. $(b,\beta)\in G$.
>
> ([[Lec10.pdf#page=10|L10, diap. 10]])

^thm

> [!proof]- Demostración (pizarras)
> **(N) ($\Rightarrow$)** Sea $\varphi$ prolongable a la derecha $\Rightarrow$ $\exists\,\psi$ una solución en $(a,b_1)$, $b_1>b$. $\psi\in C(a,b_1)$ pues $\psi$ es solución, y una solución es derivable; $(t,\psi(t))\in G$ $\forall t\in(a,b_1)$ (esquema: $a<b<b_1$). Recordemos que en un punto interior una función continua tiene límite:
> $$
> \exists\lim_{t\to b-0}\psi(t)=\psi(b)=\lim_{t\to b-0}\varphi(t),
> $$
> pues $(t,\psi(t))\in G$ $\forall t\in(a,b)$ ⟦A-L10P11⟧ $\Rightarrow$ $(b,\psi(b))\in G$; $\beta=\psi(b)$.
>
> **(S) ($\Leftarrow$)** Por el [[Teorema de Picard|teorema de Picard]] podemos resolver el problema de Cauchy con datos iniciales $(b,\beta)\in G$ ([[Lec10.pdf#page=11|L10, diap. 11]]) $\Rightarrow$ $\varphi_1(t)$ es solución del problema de Cauchy con datos iniciales $(b,\beta)$ en $(a,b_2)\ni b$ ⟦A-L10P12⟧. Consideremos
> $$
> \psi(t)=\begin{cases}\varphi(t),&t\in(a,b)\\ \varphi_1(t),&t\in[b,b_2)\end{cases}
> $$
> Según nuestra definición $\varphi\equiv\psi$ $\forall t\in(a,b)$. Hay que mostrar que $\psi$ es solución del sistema en $(a,b_2)$, es decir, hay que comprobar que $\psi\in C(a,b_2)$. $t\in(a,b)$, $t>t_0$: $\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds$. ¡Pero en $(a,b)$ $\varphi\equiv\psi$! $\Rightarrow$ $\psi(t)=x_0+\int_{t_0}^tf(s,\psi(s))ds$ $\Rightarrow$ $\psi$ satisface la ecuación integral. Por otro lado, $\psi\in C(a,b_2)$, $f\in C(a,b_2)$ $\Rightarrow$ $f(s,\psi(s))\in C(a,b_2)$ $\Rightarrow$ $\int_{t_0}^tf(s,\psi(s))ds\in C(a,b_2)$. ([[Lec10.pdf#page=12|L10, diap. 12]])
>
> Pasemos a $\lim\limits_{t\to b}$: $\psi(b)=\beta=x_0+\int_{t_0}^bf(s,\psi(s))ds$. Queda comprobar $(b,b_2)$ ⟦T-L10P13⟧. En $(b,b_2)$ $\psi(t)\equiv\varphi_1(t)$, y $\varphi_1(t)$ es solución del problema de Cauchy con datos iniciales $(b,\beta)$:
> $$
> \psi(t)=\varphi_1(t)=\beta+\int_b^tf(s,\varphi_1(s))ds=x_0+\int_{t_0}^bf(s,\psi(s))ds+\int_b^tf(s,\psi(s))ds=x_0+\int_{t_0}^tf(s,\psi(s))ds
> $$
> $\Rightarrow$ $\psi$ es solución. ∎ ([[Lec10.pdf#page=13|L10, diap. 13]])

^proof

> [!warning] ⟦A-L10P11⟧ El intervalo en la necesidad (abierto)
> En la pizarra «$\forall t\in(a,b)$ $\Rightarrow(b,\psi(b))\in G$»; el punto $b$ no pertenece a $(a,b)$ — la conclusión se sigue de la línea «$(t,\psi(t))\in G$ $\forall t\in(a,b_1)$» de la misma pizarra. ([[Lec10.pdf#page=11|L10, diap. 11]])

> [!warning] ⟦A-L10P12⟧ El intervalo de $\varphi_1$ y la continuidad de $f$ (abierto)
> «$\varphi_1$ es solución del problema de Cauchy con datos iniciales $(b,\beta)$ en $(a,b_2)\ni b$»: el teorema de Picard da una solución solo en un entorno del punto $b$ (por ejemplo, en $(b-\delta,b_2)$); se escribe «$f\in C(a,b_2)$» en lugar de $f\in C(G)$. Se transcribe como en la pizarra. ([[Lec10.pdf#page=12|L10, diap. 12]])

> [!warning] ⟦T-L10P13⟧ $(b,b_1)$ en lugar de $(b,b_2)$ (corrección aceptada, marcada)
> En la pizarra: «Queda comprobar $(b,b_1)$», «En $(b,b_1)$»; la prolongación se construyó en $[b,b_2)$ en la pizarra anterior — arriba está escrito $(b,b_2)$. ([[Lec10.pdf#page=13|L10, diap. 13]])

> [!tip] Observación (pizarra): cuándo una solución no puede prolongarse
> Una solución no puede prolongarse si
> 1. $(b,\varphi(b))$ cae en la frontera del dominio;
> 2. no $\exists$ el límite $\lim\limits_{t\to b-0}\varphi(t)$ (figura: la curva oscila cada vez más rápido al acercarse a $t=b$).
>
> ([[Lec10.pdf#page=14|L10, diap. 14]])

^remark

![[Lec10_s14_fig1.png]]

![[Lec10_s14_fig2.png]]
