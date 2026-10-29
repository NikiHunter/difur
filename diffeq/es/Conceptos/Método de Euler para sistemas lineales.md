---
id: euler-method-systems
type: method
aliases: [justificación del método de Euler para sistemas lineales, valores y vectores propios, matriz fundamental real]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=29]]", "[[Lec15-es#^s29]]", "[[Lec15.pdf#page=30]]", "[[Lec15-es#^s30]]", "[[Lec15.pdf#page=31]]", "[[Lec15-es#^s31]]", "[[Lec15.pdf#page=32]]", "[[Lec15-es#^s32]]", "[[Lec15.pdf#page=33]]", "[[Lec15-es#^s33]]", "[[Lec15.pdf#page=34]]", "[[Lec15-es#^s34]]", "[[Lec15.pdf#page=35]]", "[[Lec15-es#^s35]]"]
prereqs: ["[[Sistema lineal homogéneo con matriz constante]]", "[[Matriz fundamental]]", "[[Teorema de la forma general de una matriz fundamental]]", "[[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]"]
used_in: ["[[Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)]]"]
status: needs-check
---
# Método de Euler para sistemas lineales

El método de Euler es un método para construir $\Phi(t)$ cuando $\mathbb{P}(t)=\mathbb{A}=(a_{ij})$, $a_{ij}\in\mathbb{R}$, es una matriz constante de tamaño $(n\times n)$ ([[Sistema lineal homogéneo con matriz constante]]). ([[Lec15.pdf#page=29|L15, diap. 29]])

> [!tip] Soluciones de la forma $\gamma e^{\lambda t}$ (diapositivas)
> Consideremos un vector $\gamma\in\mathbb{R}^n$ ⟦M-L15P29⟧, un número $\lambda\in\mathbb{C}$ y la función $x(t)=\gamma e^{\lambda t}$. ¿Para qué valores de $\gamma$ y $\lambda$ la función $x(t)$ es solución del sistema?
> $$
> \frac{d}{dt}\bigl(\gamma e^{\lambda t}\bigr)=\gamma\frac{d}{dt}e^{\lambda t}=\lambda\gamma e^{\lambda t}=\mathbb{A}\gamma e^{\lambda t};\qquad\gamma e^{\lambda t}\ \text{es solución}\ \Leftrightarrow\ \mathbb{A}\gamma=\lambda\gamma.
> $$
> Nos interesan las soluciones no nulas, es decir, $\gamma\neq0$: $\lambda$ es un valor propio de la matriz $\mathbb{A}$, $\gamma$ es un vector propio asociado a $\lambda$. ([[Lec15.pdf#page=29|L15, diap. 29]])
> $$
> \mathbb{A}\gamma=\lambda\gamma=\lambda\mathbb{E}\gamma\ \Updownarrow\ (\mathbb{A}-\lambda\mathbb{E})\gamma=0,\ \text{pues}\ \gamma\neq0\ \Updownarrow\ \det(\mathbb{A}-\lambda\mathbb{E})=0.
> $$
> - $n$ raíces contadas con multiplicidad.
> - Las raíces pueden ser reales o complejas.
> - Una raíz compleja siempre aparece junto con su conjugada.
>
> ([[Lec15.pdf#page=30|L15, diap. 30]])

^idea

> [!tip] Algoritmo: tres casos (diapositivas)
> **1. Todos los valores propios de la matriz $\mathbb{A}$ son reales y simples.** $\lambda_1,\dots,\lambda_n$ son los valores propios, $\lambda_i\in\mathbb{R}$, $\lambda_i\neq\lambda_j$, $i\neq j$. Hallamos los vectores propios correspondientes $\gamma_1,\dots,\gamma_n$. Entonces $\Phi(t)=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})$ es una matriz fundamental. ([[Lec15.pdf#page=31|L15, diap. 31]])
>
> **2. La matriz $\mathbb{A}$ tiene valores propios complejos simples.** $\lambda=a+bi$, $\gamma$ es un vector propio asociado a $\lambda$; $\exists\,\bar\lambda=a-bi$ y $\bar\gamma$ es un vector propio asociado a $\bar\lambda$: $\mathbb{A}\gamma=\lambda\gamma\Rightarrow\overline{\mathbb{A}\gamma}=\overline{\lambda\gamma}\Rightarrow\mathbb{A}\bar\gamma=\bar\lambda\bar\gamma$. Consideremos las soluciones complejas $\varphi(t)=\gamma e^{\lambda t}$ y $\bar\varphi(t)=\bar\gamma e^{\bar\lambda t}$; introducimos
> $$
> \psi_1=\frac{\varphi+\bar\varphi}{2}=\mathrm{Re}\,\varphi,\qquad\psi_2=\frac{\varphi-\bar\varphi}{2i}=\mathrm{Im}\,\varphi.
> $$
> ([[Lec15.pdf#page=32|L15, diap. 32]]) $\psi_1$ y $\psi_2$ son soluciones reales; $\Phi(t)=(\varphi\ \bar\varphi\ \varphi_3\ \dots\ \varphi_n)$ es una matriz fundamental. Entonces $\Psi(t)=(\psi_1\ \psi_2\ \varphi_3\ \dots\ \varphi_n)$ es la matriz fundamental real. Podemos proceder así con todas las soluciones complejas conjugadas. ([[Lec15.pdf#page=33|L15, diap. 33]])
>
> **3. La matriz $\mathbb{A}$ tiene valores propios de multiplicidad $k>1$.** Buscamos una solución de la forma
> $$
> x(t)=\begin{pmatrix}\gamma_1(t)\\ \vdots\\ \gamma_n(t)\end{pmatrix}e^{\lambda t},\qquad\gamma_m(t)=\sum_{i=0}^{k-1}a_{im}t^i.
> $$
> Sustituimos la solución en el sistema e igualamos los coeficientes de las potencias iguales. Obtenemos un sistema (algebraico) de $nk$ ecuaciones con $nk$ incógnitas. El rango de la matriz de coeficientes de este sistema algebraico es $=nk-k$. Esto significa que $k$ incógnitas pueden elegirse arbitrariamente y las demás quedan determinadas de manera única. Anotación manuscrita: $\lambda_1$ es un valor propio de multiplicidad 3; $\gamma_1(t)$ es un vector propio; $\gamma_2(t)=t\gamma_1(t)$; $\gamma_3(t)=t^2\gamma_1(t)$ ⟦A-L15P35⟧. ([[Lec15.pdf#page=35|L15, diap. 35]])

^algo

> [!proof]- Justificación de la matriz fundamental real (pizarra)
> $$
> \Psi(t)=(\psi_1\ \psi_2\ \varphi_3\ \dots\ \varphi_n),\quad\Phi(t)=(\varphi\ \bar\varphi\ \varphi_3\ \dots\ \varphi_n),\quad
> \Psi(t)=\Phi(t)\underbrace{\begin{pmatrix}\frac12&\frac1{2i}&\\ \frac12&-\frac1{2i}&\mathbb{O}\\ \mathbb{O}&&\begin{matrix}1&&\mathbb{O}\\ &\ddots&\\ \mathbb{O}&&1\end{matrix}\end{pmatrix}}_{C};
> $$
> $$
> \psi_1=\frac{\varphi+\bar\varphi}{2},\quad\psi_2=\frac{\varphi-\bar\varphi}{2i},\qquad\det C=\begin{vmatrix}\frac12&\frac1{2i}\\ \frac12&-\frac1{2i}\end{vmatrix}=-\frac1{2i}\neq0.
> $$
> ([[Lec15.pdf#page=34|L15, diap. 34]])

^proof

> [!warning] ⟦M-L15P29⟧ $\gamma\in\mathbb{R}^n$ con $\lambda\in\mathbb{C}$ (abierto)
> En la diapositiva 29 $\gamma\in\mathbb{R}^n$, aunque $\lambda\in\mathbb{C}$; en el caso 2, para $\lambda$ complejo se toma el vector conjugado $\bar\gamma$, es decir, $\gamma$ es de hecho complejo ($\gamma\in\mathbb{C}^n$). Se transcribe como en la diapositiva. ([[Lec15.pdf#page=29|L15, diap. 29]], [[Lec15.pdf#page=32|diap. 32]])

> [!warning] ⟦A-L15P35⟧ Notación en el caso de valores propios múltiples (abierto)
> En la fórmula impresa $\gamma_1(t),\dots,\gamma_n(t)$ son las componentes de un mismo vector solución (polinomios de grado $\le k-1$), mientras que en la anotación manuscrita $\gamma_1,\gamma_2,\gamma_3$ son vectores distintos ($\gamma_2=t\gamma_1$, $\gamma_3=t^2\gamma_1$). ([[Lec15.pdf#page=35|L15, diap. 35]])

> [!gap] Qué no se demuestra en el método de Euler para sistemas
> - Caso 1: no se demuestra la independencia lineal de las columnas $\gamma_ie^{\lambda_it}$ (es decir, que $\Phi(t)$ sea una matriz fundamental).
> - Caso 2: que $\psi_1,\psi_2$ sean soluciones y que $\Psi$ sea una matriz fundamental se sigue de la pizarra 34 y del [[Teorema de la forma general de una matriz fundamental|teorema 4.2.5]], pero las diapositivas no hacen esa referencia.
> - Caso 3: la afirmación «rango $=nk-k$» se da sin demostración.
