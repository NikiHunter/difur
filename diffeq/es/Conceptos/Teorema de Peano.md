---
id: peano-theorem
type: theorem
aliases: [teorema 1.1.1, teorema 1.4.1, teorema de existencia de Peano]
tags: [ode/peano]
sources: ["[[Lec01.pdf#page=11]]", "[[Lec01-es#^s11]]", "[[Lec04.pdf#page=7]]", "[[Lec04-es#^s7]]", "[[Lec05.pdf#page=4]]", "[[Lec05-es#^s4]]", "[[Lec05.pdf#page=5]]", "[[Lec05-es#^s5]]", "[[Lec05.pdf#page=6]]", "[[Lec05-es#^s6]]", "[[Lec05.pdf#page=8]]", "[[Lec05-es#^s8]]", "[[Lec05.pdf#page=11]]", "[[Lec05-es#^s11]]", "[[Lec05.pdf#page=15]]", "[[Lec05-es#^s15]]", "[[Lec05.pdf#page=17]]", "[[Lec05-es#^s17]]", "[[Lec05.pdf#page=18]]", "[[Lec05-es#^s18]]"]
prereqs: ["[[Problema de Cauchy]]", "[[Lema de la ecuación integral equivalente]]", "[[Poligonal de Euler]]", "[[Lema de las propiedades de las poligonales de Euler]]", "[[Lema de la desigualdad para poligonales de Euler]]", "[[Lema de Arzelà–Ascoli]]", "[[Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler]]"]
used_in: ["[[Teorema de existencia para ecuaciones en forma simétrica]]"]
status: verified
---
# Teorema de Peano

> [!theorem] Teorema 1.1.1 (Peano) — enunciado de la lección 1
> Sean dados $\dfrac{dy}{dx}=f(x,y)$, $f\in C(G)$. Entonces para todo punto $(x_0,y_0)\in G$ existe una solución del problema de Cauchy con datos iniciales $(x_0,y_0)$. ([[Lec01.pdf#page=11|L1, diap. 11]])

^thm

> [!tip] Sentido geométrico
> Cualquiera que sea el punto del conjunto $G$ que elijamos, por él pasa una curva integral. Es decir, todo el dominio $G$ está cubierto por curvas integrales. ([[Lec01.pdf#page=11|L1, diap. 11]])

> [!theorem] Teorema 1.4.1 (teorema de Peano) — enunciado del §4
> $$
> \frac{dx}{dt}=f(t,x),\qquad f\in C(G),\qquad G\subset\mathbb{R}^2_{t,x} \qquad (1.4.1)
> $$
> Sea $f\in C(G)$. Entonces $\forall(t_0,x_0)\in G$ existe una solución del problema de Cauchy con datos iniciales $(t_0,x_0)$. ([[Lec04.pdf#page=7|L4, diap. 7]], [[Lec05.pdf#page=4|L5, diap. 4]])

^thm2

> [!proof]- Comienzo de la demostración (pizarras de la lección 5)
> Ahora nos basta con demostrar que $\exists$ una solución de la ecuación integral $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds$ (por el [[Lema de la ecuación integral equivalente|lema 1.4.1]]).
>
> **1)** Construimos en $G$ un rectángulo $R=\{(t,x):|t-t_0|\le a,\ |x-x_0|\le b\}$; $a,b$ se elige de modo que $R\subset G$. $R$ siempre puede construirse, pues $G$ es un dominio. $R$ es un conjunto cerrado y acotado $\Rightarrow$ $R$ es compacto. ([[Lec05.pdf#page=5|L5, diap. 5]])
>
> $R\subset G$, $R$ es compacto, $f\in C(G)$ $\Rightarrow$ $f\in C(R)$ y $f$ alcanza en $R$ sus valores máximo y mínimo.
>
> **2)** $M:=\max\limits_{(t,x)\in R}|f(t,x)|$, $h:=\min\Bigl\{a,\dfrac bM\Bigr\}$. Demostremos que la solución de la ecuación integral existe en $[t_0,t_0+h]$.
>
> **3)** Consideremos la partición $[t_0,t_0+h]$: $t_0<t_1<t_2<\dots<t_k=t_0+h$ — y construyamos la [[Poligonal de Euler|poligonal de Euler]]. ([[Lec05.pdf#page=6|L5, diap. 6]])

^proof-start

> [!proof]- Poligonales de Euler y elección de una subsucesión
> Propiedades de la poligonal: [[Lema de las propiedades de las poligonales de Euler|lema 1.4.2]] ($g$ está definida en $[t_0,t_0+h]$, $(t,g(t))\in R$, $g(t)=x_0+\int_{t_0}^tg'(s)ds$) y [[Lema de la desigualdad para poligonales de Euler|lema 1.4.3]] ($|g'(t)-f(t,g(t))|<\varepsilon$ para una partición fina). ([[Lec05.pdf#page=8|L5, diap. 8]], [[Lec05.pdf#page=11|diap. 11]])
>
> Ahora, para cada $n\in\mathbb{N}$ construimos en $[t_0,t_0+h]$ poligonales de Euler $g_n(t)$ tales que $|g_n'(t)-f(t,g_n(t))|<\dfrac1n$. Por el [[Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler|lema 1.4.5]] la sucesión $\{g_n(t)\}$ es uniformemente acotada y equicontinua en $[t_0,t_0+h]$. Según el [[Lema de Arzelà–Ascoli|lema de Arzelà–Ascoli]] tiene una subsucesión uniformemente convergente $\{g_{n_p}(t)\}$:
> $$
> g_{n_p}(t)\rightrightarrows\varphi(t),\qquad n\to\infty,\qquad t\in[t_0,t_0+h].
> $$
> ([[Lec05.pdf#page=15|L5, diap. 15]])

^proof-middle

> [!proof]- Final de la demostración (pizarras)
> $g_n(t)\rightrightarrows\varphi(t)$, $n\mapsto\infty$, $t\in[t_0,t_0+h]$ (en la pizarra la subsucesión se denota de nuevo $g_n$).
>
> **1.** $\varphi\in C$, pues $g_n\in C$, y el límite de funciones continuas es continuo.
>
> **2.** $(t,g_n(t))\in R$; fijemos $t\in[t_0,t_0+h]$; cuando $n\mapsto\infty$: $(t,g_n(t))\to(t,\varphi(t))$ — «de la continuidad uniforme se sigue la puntual» (por el sentido, de la **convergencia** uniforme, ⟦T-L05P17⟧). $R$ es cerrado, $R\subset G$ $\Rightarrow$ $(t,\varphi(t))\in R$ $\Rightarrow$ $(t,\varphi(t))\in G$.
>
> **3.** $g_n(t)=x_0+\displaystyle\int_{t_0}^{t}g_n'(s)ds$;
> $$
> \Bigl|\varphi(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|=\Bigl|\varphi(t)-x_0\pm g_n(t)-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\le
> $$
> ([[Lec05.pdf#page=17|L5, diap. 17]])
> $$
> \le\underbrace{|\varphi(t)-g_n(t)|}_{\to0,\ n\to\infty}+\Bigl|g_n(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\qquad\Bigl(\pm\int_{t_0}^{t}f(s,g_n(s))ds\Bigr).
> $$
> Recordemos que $g_n(t_0)=x_0$ $\forall n$ $\Rightarrow$ $\displaystyle\int_{t_0}^{t}g_n'(s)ds=g_n(t)-g_n(t_0)=g_n(t)-x_0$.
> $$
> \Bigl|\varphi(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\le\underbrace{|\varphi(t)-g_n(t)|}_{\to0}+\underbrace{\Bigl|\int_{t_0}^{t}\bigl(g_n'(s)-f(s,g_n(s))\bigr)ds\Bigr|}_{\to0}+\underbrace{\Bigl|\int_{t_0}^{t}\bigl[f(s,g_n(s))-f(s,\varphi(s))\bigr]ds\Bigr|}_{\to0}\quad(n\mapsto\infty).
> $$
> (en el término central la pizarra tiene $g_n'(t)$ — ⟦T-L05P18⟧). ∎ ([[Lec05.pdf#page=18|L5, diap. 18]])

^proof-end

> [!warning] ⟦T-L05P17⟧ «Continuidad uniforme» en lugar de «convergencia uniforme» (corrección aceptada, marcada)
> En la pizarra: «de la continuidad uniforme se sigue la puntual». Por el sentido del paso (obtener $g_n(t)\to\varphi(t)$ en un punto fijo a partir de $g_n\rightrightarrows\varphi$) se trata de la **convergencia uniforme**. ([[Lec05.pdf#page=17|L5, diap. 17]])

> [!warning] ⟦T-L05P18⟧ La variable de integración (corrección aceptada, marcada)
> En el término central de la estimación final la pizarra tiene $g_n'(t)$ bajo $\int\dots ds$; por la línea anterior ($\int_{t_0}^{t}g_n'(s)ds=g_n(t)-x_0$) debería ser $g_n'(s)$. ([[Lec05.pdf#page=18|L5, diap. 18]])

> [!gap] Lo que las diapositivas no demuestran
> - La solución se construye solo en $[t_0,t_0+h]$ («Demostremos que la solución de la ecuación integral existe en $[t_0,t_0+h]$», [[Lec05.pdf#page=6|L5, diap. 6]]); las diapositivas no tratan el segmento $[t_0-h,t_0]$ ni el paso a un intervalo que contenga $t_0$.
> - Por qué cada uno de los tres términos tiende a cero solo se indica en la pizarra con flechas «$\to0$».
