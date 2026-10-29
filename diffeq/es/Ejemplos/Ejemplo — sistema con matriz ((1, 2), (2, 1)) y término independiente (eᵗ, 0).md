---
id: example-system-1221
type: example
aliases: ["y1' = y1 + 2y2 + e^t, y2' = 2y1 + y2", ejemplo de los métodos de Euler y Lagrange para sistemas]
tags: [ode/linear-systems]
sources: ["[[Lec16.pdf#page=14]]", "[[Lec16-es#^s14]]", "[[Lec16.pdf#page=15]]", "[[Lec16-es#^s15]]", "[[Lec16.pdf#page=16]]", "[[Lec16-es#^s16]]"]
prereqs: ["[[Método de Euler para sistemas lineales]]", "[[Método de Lagrange para sistemas lineales]]"]
used_in: []
status: verified
---
# Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)

> [!example] Ejemplo (pizarras de la lección 16)
> $$
> \begin{cases}\dot y_1=y_1+2y_2+e^t\\ \dot y_2=2y_1+y_2\end{cases}\qquad\mathbb{P}(t)=\mathbb{A}=\begin{pmatrix}1&2\\ 2&1\end{pmatrix},\quad\mathbb{Q}(t)=\begin{pmatrix}e^t\\ 0\end{pmatrix}
> $$
> $$
> \det(\mathbb{A}-\lambda E)=0:\ \begin{vmatrix}1-\lambda&2\\ 2&1-\lambda\end{vmatrix}=(1-\lambda)^2-4=0,\ (1-\lambda)^2=4\to1-\lambda=\pm2\ \Rightarrow\ \lambda_1=3,\ \lambda_2=-1.
> $$
> ([[Lec16.pdf#page=14|L16, diap. 14]])
>
> $(\mathbb{A}-\lambda E)\binom{y_1}{y_2}=0$:
> - $\boxed{\lambda=3}$: $\begin{pmatrix}-2&2\\ 2&-2\end{pmatrix}\binom{y_1}{y_2}=\binom00$, $y_1=y_2$ $\Rightarrow$ $\gamma_1=\binom11$;
> - $\boxed{\lambda=-1}$: $\begin{pmatrix}2&2\\ 2&2\end{pmatrix}\binom{y_1}{y_2}=\binom00$, $y_1=-y_2$ $\Rightarrow$ $\gamma_2=\binom{-1}{1}$;
> $$
> \Phi(t)=\bigl(\gamma_1e^{3t}\ \ \gamma_2e^{-t}\bigr)=\begin{pmatrix}e^{3t}&-e^{-t}\\ e^{3t}&e^{-t}\end{pmatrix},\qquad\Phi^{-1}(t)=\frac12\begin{pmatrix}e^{-3t}&e^{-3t}\\ -e^{t}&e^{t}\end{pmatrix},\qquad\varphi=\Phi\cdot\int\Phi^{-1}\cdot\mathbb{Q}\,dt.
> $$
> ([[Lec16.pdf#page=15|L16, diap. 15]])
> $$
> \Phi^{-1}\cdot\mathbb{Q}=\frac12\begin{pmatrix}e^{-2t}\\ -e^{2t}\end{pmatrix},\qquad\int\Phi^{-1}\mathbb{Q}\,dt=\frac12\begin{pmatrix}\int e^{-2t}dt\\ -\int e^{2t}dt\end{pmatrix}=-\frac14\begin{pmatrix}e^{-2t}\\ e^{2t}\end{pmatrix},
> $$
> $$
> \varphi(t)=\Bigl(-\frac14\Bigr)\begin{pmatrix}e^{3t}&-e^{-t}\\ e^{3t}&e^{-t}\end{pmatrix}\begin{pmatrix}e^{-2t}\\ e^{2t}\end{pmatrix}=\Bigl(-\frac14\Bigr)\begin{pmatrix}e^t-e^t\\ e^t+e^t\end{pmatrix}=-\frac12\begin{pmatrix}0\\ e^t\end{pmatrix},
> $$
> $$
> y(t)=\Phi\cdot C+\varphi(t)=c_1\begin{pmatrix}e^{3t}\\ e^{3t}\end{pmatrix}+c_2\begin{pmatrix}-e^{-t}\\ e^{-t}\end{pmatrix}-\frac12\begin{pmatrix}0\\ e^t\end{pmatrix}.
> $$
> ([[Lec16.pdf#page=16|L16, diap. 16]])

^example

La aritmética del ejemplo se comprobó durante la transcripción (etapa 1): no se encontraron errores. ([[Lec16.pdf#page=16|L16, diap. 16]])
