---
id: real-fundamental-system
type: lemma
aliases: [lema 3.3.4, SFS real, par de raíces complejas]
tags: [ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=12]]", "[[Lec13-es#^s12]]", "[[Lec13.pdf#page=13]]", "[[Lec13-es#^s13]]", "[[Lec13.pdf#page=14]]", "[[Lec13-es#^s14]]", "[[Lec13.pdf#page=17]]", "[[Lec13-es#^s17]]"]
prereqs: ["[[Sistema fundamental de soluciones]]", "[[Wronskiano]]", "[[Polinomio característico]]", "[[Teorema de las propiedades del wronskiano]]"]
used_in: ["[[Método de Euler]]"]
status: verified
---
# Sistema fundamental real de soluciones

Observación (manuscrita sobre el lema): las raíces de $p_n(\lambda)$ pueden ser complejas $\Rightarrow$ $\lambda\in\mathbb{C}$ $\Rightarrow$ los enunciados de los lemas 3.3.1–3.3.3 siguen siendo válidos. ([[Lec13.pdf#page=12|L13, diap. 12]])

> [!theorem] Lema 3.3.4
> Sean $y_1,\dots,y_n$ un sistema fundamental de soluciones de la EDLH-$n$. Supongamos además que $y_1=\overline{y}_2$. Pongamos
> $$
> \psi_1=\frac{y_1+y_2}{2},\qquad\psi_2=\frac{y_1-y_2}{2i}.
> $$
> Entonces $\psi_1,\psi_2,y_3,\dots,y_n$ también es un sistema fundamental de soluciones.
>
> Anotación manuscrita: $y_1(t)=a(t)+ib(t)$, $y_2(t)=a(t)-ib(t)$ $\Rightarrow$ $y_1=\overline{y_2}$. ([[Lec13.pdf#page=12|L13, diap. 12]])

^thm

> [!proof]- Demostración (pizarras)
> **①** $\psi_1,\psi_2$ son soluciones de la EDLH-$n$, pues son combinaciones lineales de soluciones.
>
> **②** Consideremos los wronskianos
> $$
> \Phi=\begin{pmatrix}y_1&y_2&\dots&y_n\\ y_1'&y_2'&\dots&y_n'\\ \dots&\dots&\dots&\dots\\ y_1^{(n-1)}&y_2^{(n-1)}&\dots&y_n^{(n-1)}\end{pmatrix},\qquad
> \Psi=\begin{pmatrix}\psi_1&\psi_2&y_3&\dots&y_n\\ \psi_1'&\psi_2'&y_3'&\dots&y_n'\\ \dots&\dots&\dots&\dots&\dots\\ \psi_1^{(n-1)}&\psi_2^{(n-1)}&y_3^{(n-1)}&\dots&y_n^{(n-1)}\end{pmatrix}.
> $$
> $y_1,\dots,y_n$ es un SFS $\Rightarrow$ $\det\Phi\neq0$. Mostremos que $\det\Psi\neq0$. Introducimos la matriz
> $$
> K=\begin{pmatrix}\frac12&\frac1{2i}&\\ \frac12&-\frac1{2i}&\mathbb{O}\\ \mathbb{O}&&\begin{matrix}1&&\mathbb{O}\\ &\ddots&\\ \mathbb{O}&&1\end{matrix}\end{pmatrix}_{n\times n}
> $$
> ([[Lec13.pdf#page=13|L13, diap. 13]])
> $$
> \det K=\det\begin{pmatrix}\frac12&\frac1{2i}\\ \frac12&-\frac1{2i}\end{pmatrix}\cdot1=-\frac1{4i}-\frac1{4i}=-\frac1{2i}\neq0,\qquad
> \det\Psi=\underbrace{\det\Phi}_{\neq0}\cdot\underbrace{\det K}_{\neq0}\neq0.
> $$
> Es decir, $\psi_1,\psi_2,y_3,\dots,y_n$ son soluciones de la EDLH-$n$ y su wronskiano $\neq0$ $\Rightarrow$ $\psi_1,\psi_2,y_3,\dots,y_n$ son linealmente independientes $\Rightarrow$ forman un SFS. ∎ ([[Lec13.pdf#page=14|L13, diap. 14]])

^proof

> [!tip] Lo que la pizarra no escribe
> La igualdad $\Psi=\Phi K$ no se escribe explícitamente en la pizarra; solo se usa $\det\Psi=\det\Phi\cdot\det K$. ([[Lec13.pdf#page=14|L13, diap. 14]])

> [!example] Un par de raíces complejas (pizarra)
> $$
> \lambda_1=\alpha+i\beta:\ e^{\lambda_1t}=e^{(\alpha+i\beta)t}=e^{\alpha t}(\cos\beta t+i\sin\beta t);\qquad
> \lambda_2=\alpha-i\beta:\ e^{\lambda_2t}=e^{(\alpha-i\beta)t}=e^{\alpha t}(\cos\beta t-i\sin\beta t);
> $$
> $$
> \left.\begin{array}{l}y_1=e^{\alpha t}\cos\beta t+ie^{\alpha t}\sin\beta t\\ y_2=e^{\alpha t}\cos\beta t-ie^{\alpha t}\sin\beta t\end{array}\right\}\Rightarrow\
> \psi_1=\frac{y_1+y_2}{2}=e^{\alpha t}\cos\beta t,\qquad\psi_2=\frac{y_1-y_2}{2i}=e^{\alpha t}\sin\beta t.
> $$
> ([[Lec13.pdf#page=17|L13, diap. 17]])

^example
