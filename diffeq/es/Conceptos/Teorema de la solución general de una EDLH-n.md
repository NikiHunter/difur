---
id: homogeneous-general-solution
type: theorem
aliases: [teorema 3.2.4, corolario 3.2.3, solución general de una EDLH-n, un SFS es una base]
tags: [ode/linear-homogeneous]
sources: ["[[Lec13.pdf#page=4]]", "[[Lec13-es#^s4]]", "[[Lec13.pdf#page=5]]", "[[Lec13-es#^s5]]", "[[Lec13.pdf#page=6]]", "[[Lec13-es#^s6]]", "[[Lec13.pdf#page=7]]", "[[Lec13-es#^s7]]"]
prereqs: ["[[Sistema fundamental de soluciones]]", "[[Teorema de las propiedades del wronskiano]]", "[[Teorema de existencia y unicidad para EDL-n]]", "[[Teorema de la linealidad del operador L]]"]
used_in: ["[[Método de Euler]]", "[[Teorema de la solución general de una EDLNH-n]]"]
status: verified
---
# Teorema de la solución general de una EDLH-n

> [!theorem] Teorema 3.2.4
> Sea $\varphi_1,\dots,\varphi_n$ un sistema fundamental de soluciones de la EDLH-$n$.
>
> Entonces para toda solución $x(t)$ de la EDLH-$n$ existe un *único* conjunto de constantes $c_1,\dots,c_n$ tal que
> $$
> x(t)=c_1\varphi_1(t)+\dots+c_n\varphi_n(t).
> $$
> ([[Lec13.pdf#page=4|L13, diap. 4]])

^thm

> [!theorem] Corolario 3.2.3
> Un SFS es una base del espacio lineal de soluciones de la EDLH-$n$.
>
> **Conclusión:** para hallar todas las soluciones de la EDLH-$n$ basta con hallar un SFS. ([[Lec13.pdf#page=4|L13, diap. 4]])

^cor

> [!proof]- Demostración (pizarras)
> Consideremos $x(t)$, una solución arbitraria de la EDLH-$n$, y tomemos un punto arbitrario $t_0\in(a,b)$. Planteamos el sistema algebraico lineal con incógnitas $c_1,\dots,c_n$:
> $$
> \begin{cases}c_1\varphi_1(t_0)+\dots+c_n\varphi_n(t_0)=x(t_0)\\ c_1\varphi_1'(t_0)+\dots+c_n\varphi_n'(t_0)=x'(t_0)\\ \dots\dots\dots\\ c_1\varphi_1^{(n-1)}(t_0)+\dots+c_n\varphi_n^{(n-1)}(t_0)=x^{(n-1)}(t_0)\end{cases}
> $$
> $\Rightarrow$ el determinante de la matriz de coeficientes de este sistema
> $$
> \begin{vmatrix}\varphi_1(t_0)&\dots&\varphi_n(t_0)\\ \varphi_1'(t_0)&\dots&\varphi_n'(t_0)\\ \dots&\dots&\dots\\ \varphi_1^{(n-1)}(t_0)&\dots&\varphi_n^{(n-1)}(t_0)\end{vmatrix}\neq0\ \Rightarrow
> $$
> ([[Lec13.pdf#page=5|L13, diap. 5]])
>
> $\Rightarrow$ $\exists$ un único conjunto $\tilde c_1,\dots,\tilde c_n$, y $\tilde x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)$ es solución de la EDLH-$n$ por ser combinación lineal de soluciones;
> $$
> \left.\begin{array}{l}\tilde x(t_0)=\tilde c_1\varphi_1(t_0)+\dots+\tilde c_n\varphi_n(t_0)=x(t_0)\\ \tilde x'(t_0)=x'(t_0)\\ \dots\dots\\ \tilde x^{(n-1)}(t_0)=x^{(n-1)}(t_0)\end{array}\right\}\Rightarrow\ \text{por el teorema de unicidad}\ \tilde x(t)\equiv x(t)
> $$
> $\Rightarrow$ $x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)$. Demostremos ahora que tal descomposición es única. ([[Lec13.pdf#page=6|L13, diap. 6]])
>
> Supongamos que existen $x(t)=c_1\varphi_1(t)+\dots+c_n\varphi_n(t)$ y $x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)$ $\Rightarrow$ $0=(c_1-\tilde c_1)\varphi_1(t)+\dots+(c_n-\tilde c_n)\varphi_n(t)$; $\varphi_1,\dots,\varphi_n$ son linealmente independientes $\Rightarrow$ $c_1-\tilde c_1=0$, …, $c_n-\tilde c_n=0$ $\Rightarrow$ la descomposición según $(\varphi_1,\dots,\varphi_n)$ es única. ∎ ([[Lec13.pdf#page=7|L13, diap. 7]])

^proof
