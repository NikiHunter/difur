---
type: cheat-sheet
part: [1, 2]
tags: [exam]
---
# Cheat sheet

The key statements and formulas of the course — one line each, with a slide reference. Where the slide has a misprint, the corrected version is given together with the marker `⟦ID⟧` (details in [[Issues register]]).

## Chapter 1. First-order ODEs

- A solution $y'=f(x,y)$ on $(a,b)$: $\exists y'$, $(x,y(x))\in G$, $y'\equiv f(x,y)$; Cauchy problem: $(a,b)\ni x_0$, $y(x_0)=y_0$ ([[Lec01.pdf#page=8|L1, sl. 8]], [[Lec01.pdf#page=10|sl. 10]]).
- Peano: $f\in C(G)$ ⇒ the Cauchy problem has a solution; uniqueness: $f,\ \frac{\partial f}{\partial y}\in C(G)$ ([[Lec01.pdf#page=11|L1, sl. 11]], [[Lec01.pdf#page=12|sl. 12]]).
- Direction field: $k=f(x,y)$; isoclines $f(x,y)=c$ ([[Lec01.pdf#page=15|L1, sl. 15]], [[Lec02.pdf#page=5|L2, sl. 5]]).
- $m\,dx+n\,dy=0$: a singular point $m=n=0$, a non-singular one $m^2+n^2\neq0$; uniqueness for $m,n\in C^1$, $m\cdot n\neq0$ ([[Lec02.pdf#page=9|L2, sl. 9]], [[Lec02.pdf#page=10|sl. 10]], [[Lec02.pdf#page=16|sl. 16]]).
- Integral: $u\in C^1$, $u_xn-u_ym\equiv0$; smooth: $|u_x|+|u_y|\neq0$; general integral $u=c$ ([[Lec02.pdf#page=19|L2, sl. 19]], [[Lec02.pdf#page=22|sl. 22]], [[Lec02.pdf#page=24|sl. 24]]).
- Separated variables: $\int_{x_0}^xm(s)ds+\int_{y_0}^yn(t)dt=C$ ([[Lec03.pdf#page=6|L3, sl. 6]]).
- Separable: divide by $m_2(x)n_1(y)$, check $m_2\equiv0$, $n_1\equiv0$ ([[Lec03.pdf#page=7|L3, sl. 7]]).
- Exact equations: $\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}$; $u=\int_{x_0}^xm(s,y)ds+\int_{y_0}^yn(x_0,t)dt$ ([[Lec03.pdf#page=10|L3, sl. 10]], [[Lec03.pdf#page=14|sl. 14]]).
- Integrating factor: $\mu(x)=e^{\int f(x)dx}$, $f=\frac{n_x-m_y}{-n}$; $\mu(y)=e^{\int f(y)dy}$, $f=\frac{n_x-m_y}{m}$; in the general case $f(w)=\frac{n_x-m_y}{m w_y-n w_x}$ ⟦M-L03P18⟧ ([[Lec03.pdf#page=20|L3, sl. 20]], [[Lec03.pdf#page=19|sl. 19]]).
- Linear: $y=e^{\int p\,dx}\bigl(C+\int e^{-\int p\,dx}q\,dx\bigr)$ ([[Lec04.pdf#page=4|L4, sl. 4]]).
- Integral equation: $\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds$ ⟦F-L04P08⟧ ([[Lec04.pdf#page=9|L4, sl. 9]]).
- Proof of Peano's theorem: $R$, $M=\max_R|f|$, $h=\min\{a,\frac bM\}$ ⟦S-L05P08⟧; polygon $g(t)=g(t_m)+f(t_m,g(t_m))(t-t_m)$; $|g_n'-f|<\frac1n$; Arzelà–Ascoli ([[Lec05.pdf#page=6|L5, sl. 6]], [[Lec05.pdf#page=7|sl. 7]], [[Lec05.pdf#page=15|sl. 15]]).

## Chapter 2. Systems of DEs

- Norms: $\frac1{\sqrt m}\|x\|\le|x|\le\|x\|$; $\|\mathbb{A}\|=\max|a_{ij}|$, $|c_{ij}|\le n\|\mathbb{A}\|\|\mathbb{B}\|$ ([[Lec06.pdf#page=10|L6, sl. 10]], [[Lec06.pdf#page=12|sl. 12]]).
- Order $m$ → system: $y_k=x^{(k-1)}$, $y_m'=f(t,y_1,\dots,y_m)$ ⟦T-L06P08⟧ ([[Lec06.pdf#page=8|L6, sl. 8]]).
- Lipschitz: $|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|$; $\frac{\partial f}{\partial x}\in C(G)\Rightarrow f\in\mathrm{Lip}_{x,loc}$; $\mathrm{Lip}_{x,loc}$ ⇒ $\mathrm{Lip}_x$ on compact sets ([[Lec07.pdf#page=4|L7, sl. 4]], [[Lec07.pdf#page=7|sl. 7]], [[Lec07.pdf#page=11|sl. 11]]).
- Picard: $\varphi_{m+1}=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds$; $|\varphi_{m+1}-\varphi_m|\le\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}$; $\sum a_m\le\frac MLe^{Lh}$ ([[Lec08.pdf#page=7|L8, sl. 7]], [[Lec08.pdf#page=11|sl. 11]], [[Lec09.pdf#page=7|L9, sl. 7]]).
- Gronwall: $0\le u\le\lambda+\mu|\int_{t_0}^tu|$ ⇒ $u\le\lambda e^{\mu|t-t_0|}$; for $\lambda=0$ $u\equiv0$ ([[Lec09.pdf#page=12|L9, sl. 12]], [[Lec09.pdf#page=14|sl. 14]]).
- Uniqueness: $f\in C$, $f\in\mathrm{Lip}_{x,loc}$ ⇒ $G$ is a uniqueness domain; $f,\frac{\partial f}{\partial x}\in C$ ⇒ existence and uniqueness ([[Lec10.pdf#page=4|L10, sl. 4]], [[Lec10.pdf#page=8|sl. 8]]).
- Extendable to the right beyond $b$ ⇔ $\exists\lim_{t\to b-0}\varphi=\beta$ and $(b,\beta)\in G$; the complete solution is unique and leaves every compact set ([[Lec10.pdf#page=10|L10, sl. 10]], [[Lec11a.pdf#page=4|L11a, sl. 4]], [[Lec11a.pdf#page=7|sl. 7]]).

## Chapter 3. Linear DEs of order n

- LDE-$n$ → system $y'=\mathbb{P}y+\mathbb{Q}$, the last row of $\mathbb{P}$: $(-p_n,\dots,-p_1)$ ⟦T-L11bP09⟧ ([[Lec11b.pdf#page=9|L11b, sl. 9]]).
- Wronskian: dependence ⇔ $\mathcal W\equiv0$ ⇔ $\mathcal W(t_0)=0$ (for solutions) ([[Lec12.pdf#page=8|L12, sl. 8]]).
- FSS: solutions with initial data $e_1,\dots,e_n$ at $t_0$, $\mathcal W(t_0)=1$; general solution $x=\sum c_i\varphi_i$ ([[Lec12.pdf#page=14|L12, sl. 14]], [[Lec13.pdf#page=4|L13, sl. 4]]).
- Euler: $p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n$; a root of multiplicity $m$ → $t^ke^{\lambda_0t}$, $k<m$; a pair $\alpha\pm\beta i$ → $e^{\alpha t}\cos\beta t$, $e^{\alpha t}\sin\beta t$ ([[Lec13.pdf#page=8|L13, sl. 8]], [[Lec13.pdf#page=16|sl. 16]]).
- ILDE-$n$: $x=\psi+\sum c_iy_i$ ([[Lec14.pdf#page=5|L14, sl. 5]]).
- Lagrange: $\sum\alpha_i'y_i^{(k)}=0$ ($k\le n-2$), $\sum\alpha_i'y_i^{(n-1)}=q$; for $n=2$: $\alpha_1'=-\frac{x_2f}{W}$, $\alpha_2'=+\frac{x_1f}{W}$ ⟦M-L14P09⟧ ([[Lec14.pdf#page=7|L14, sl. 7]], [[Lec14.pdf#page=9|sl. 9]]).

## Chapter 4. Linear systems of DEs

- $x'=\mathbb{P}(t)x+Q(t)$: a solution exists, $(a,b)\times\mathbb{R}^n$ is a uniqueness domain, complete solutions on $(a,b)$ ([[Lec15.pdf#page=7|L15, sl. 7]]).
- $W=\det(x_1,\dots,x_n)$: dependence ⇔ $W\equiv0$ ⇔ $W(t_0)=0$ ⟦M-L15P14⟧ ([[Lec15.pdf#page=11|L15, sl. 11]], [[Lec15.pdf#page=14|sl. 14]]).
- Fundamental matrix: $x=\Phi c$; all of them are $\Phi\mathbb{A}$, $\det\mathbb{A}\neq0$; $\Phi'=\mathbb{P}\Phi$ ([[Lec15.pdf#page=18|L15, sl. 18]], [[Lec15.pdf#page=20|sl. 20]], [[Lec15.pdf#page=23|sl. 23]]).
- Inhomogeneous: $x=\Phi c+\varphi$; Lagrange: $\varphi=\Phi\int\Phi^{-1}Q\,dt$ ([[Lec15.pdf#page=24|L15, sl. 24]], [[Lec15.pdf#page=26|sl. 26]]).
- Euler: $\mathbb{A}\gamma=\lambda\gamma$, $\det(\mathbb{A}-\lambda\mathbb{E})=0$; $\Phi=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})$; for a pair, $\mathrm{Re}$, $\mathrm{Im}$ ([[Lec15.pdf#page=30|L15, sl. 30]], [[Lec15.pdf#page=31|sl. 31]], [[Lec15.pdf#page=32|sl. 32]]).
- Ostrogradsky–Liouville: $W(t)=W(t_0)e^{\int_{t_0}^t\mathrm{Sp}\,\mathbb{P}(\tau)d\tau}$ ⟦T-L16P05⟧; for an HLDE-$n$ $\mathcal W(t)=\mathcal W(t_0)e^{-\int_{t_0}^tp_1dt}$ ([[Lec16.pdf#page=11|L16, sl. 11]], [[Lec16.pdf#page=13|sl. 13]]).
