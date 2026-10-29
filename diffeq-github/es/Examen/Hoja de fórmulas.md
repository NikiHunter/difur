---
type: hoja-de-fórmulas
tags:
- examen
---
# Hoja de fórmulas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Examen/Hoja de fórmulas.md`](<../../../diffeq/es/Examen/Hoja de fórmulas.md>). Edite la fuente, no este archivo.

Los enunciados y las fórmulas clave del curso, uno por línea y con referencia a la diapositiva. Donde la diapositiva tiene una errata, se da la versión corregida junto con el marcador `⟦ID⟧` (detalles en [Registro de incidencias](<../Registro de incidencias.md>)).

## Capítulo 1. EDO de primer orden

- Solución $`y'=f(x,y)`$ en $`(a,b)`$: $`\exists y'`$, $`(x,y(x))\in G`$, $`y'\equiv f(x,y)`$; problema de Cauchy: $`(a,b)\ni x_0`$, $`y(x_0)=y_0`$ ([L1, diap. 8](../Fuentes/Texto/Lec01-es.md#s8), [diap. 10](../Fuentes/Texto/Lec01-es.md#s10)).
- Peano: $`f\in C(G)`$ ⇒ el problema de Cauchy tiene solución; unicidad: $`f,\ \frac{\partial f}{\partial y}\in C(G)`$ ([L1, diap. 11](../Fuentes/Texto/Lec01-es.md#s11), [diap. 12](../Fuentes/Texto/Lec01-es.md#s12)).
- Campo de direcciones: $`k=f(x,y)`$; isoclinas $`f(x,y)=c`$ ([L1, diap. 15](../Fuentes/Texto/Lec01-es.md#s15), [L2, diap. 5](../Fuentes/Texto/Lec02-es.md#s5)).
- $`m\,dx+n\,dy=0`$: un punto singular $`m=n=0`$, uno no singular $`m^2+n^2\neq0`$; unicidad para $`m,n\in C^1`$, $`m\cdot n\neq0`$ ([L2, diap. 9](../Fuentes/Texto/Lec02-es.md#s9), [diap. 10](../Fuentes/Texto/Lec02-es.md#s10), [diap. 16](../Fuentes/Texto/Lec02-es.md#s16)).
- Integral: $`u\in C^1`$, $`u_xn-u_ym\equiv0`$; suave: $`|u_x|+|u_y|\neq0`$; integral general $`u=c`$ ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19), [diap. 22](../Fuentes/Texto/Lec02-es.md#s22), [diap. 24](../Fuentes/Texto/Lec02-es.md#s24)).
- Variables separadas: $`\int_{x_0}^xm(s)ds+\int_{y_0}^yn(t)dt=C`$ ([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6)).
- Separables: dividir entre $`m_2(x)n_1(y)`$, comprobar $`m_2\equiv0`$, $`n_1\equiv0`$ ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7)).
- Ecuaciones exactas: $`\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}`$; $`u=\int_{x_0}^xm(s,y)ds+\int_{y_0}^yn(x_0,t)dt`$ ([L3, diap. 10](../Fuentes/Texto/Lec03-es.md#s10), [diap. 14](../Fuentes/Texto/Lec03-es.md#s14)).
- Factor integrante: $`\mu(x)=e^{\int f(x)dx}`$, $`f=\frac{n_x-m_y}{-n}`$; $`\mu(y)=e^{\int f(y)dy}`$, $`f=\frac{n_x-m_y}{m}`$; en el caso general $`f(w)=\frac{n_x-m_y}{m w_y-n w_x}`$ ⟦M-L03P18⟧ ([L3, diap. 20](../Fuentes/Texto/Lec03-es.md#s20), [diap. 19](../Fuentes/Texto/Lec03-es.md#s19)).
- Lineal: $`y=e^{\int p\,dx}\bigl(C+\int e^{-\int p\,dx}q\,dx\bigr)`$ ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4)).
- Ecuación integral: $`\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds`$ ⟦F-L04P08⟧ ([L4, diap. 9](../Fuentes/Texto/Lec04-es.md#s9)).
- Demostración del teorema de Peano: $`R`$, $`M=\max_R|f|`$, $`h=\min\{a,\frac bM\}`$ ⟦S-L05P08⟧; poligonal $`g(t)=g(t_m)+f(t_m,g(t_m))(t-t_m)`$; $`|g_n'-f|<\frac1n`$; Arzelà–Ascoli ([L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6), [diap. 7](../Fuentes/Texto/Lec05-es.md#s7), [diap. 15](../Fuentes/Texto/Lec05-es.md#s15)).

## Capítulo 2. Sistemas de ED

- Normas: $`\frac1{\sqrt m}\|x\|\le|x|\le\|x\|`$; $`\|\mathbb{A}\|=\max|a_{ij}|`$, $`|c_{ij}|\le n\|\mathbb{A}\|\|\mathbb{B}\|`$ ([L6, diap. 10](../Fuentes/Texto/Lec06-es.md#s10), [diap. 12](../Fuentes/Texto/Lec06-es.md#s12)).
- Orden $`m`$ → sistema: $`y_k=x^{(k-1)}`$, $`y_m'=f(t,y_1,\dots,y_m)`$ ⟦T-L06P08⟧ ([L6, diap. 8](../Fuentes/Texto/Lec06-es.md#s8)).
- Lipschitz: $`|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|`$; $`\frac{\partial f}{\partial x}\in C(G)\Rightarrow f\in\mathrm{Lip}_{x,loc}`$; $`\mathrm{Lip}_{x,loc}`$ ⇒ $`\mathrm{Lip}_x`$ en compactos ([L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4), [diap. 7](../Fuentes/Texto/Lec07-es.md#s7), [diap. 11](../Fuentes/Texto/Lec07-es.md#s11)).
- Picard: $`\varphi_{m+1}=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds`$; $`|\varphi_{m+1}-\varphi_m|\le\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}`$; $`\sum a_m\le\frac MLe^{Lh}`$ ([L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7), [diap. 11](../Fuentes/Texto/Lec08-es.md#s11), [L9, diap. 7](../Fuentes/Texto/Lec09-es.md#s7)).
- Gronwall: $`0\le u\le\lambda+\mu|\int_{t_0}^tu|`$ ⇒ $`u\le\lambda e^{\mu|t-t_0|}`$; para $`\lambda=0`$ $`u\equiv0`$ ([L9, diap. 12](../Fuentes/Texto/Lec09-es.md#s12), [diap. 14](../Fuentes/Texto/Lec09-es.md#s14)).
- Unicidad: $`f\in C`$, $`f\in\mathrm{Lip}_{x,loc}`$ ⇒ $`G`$ es un dominio de unicidad; $`f,\frac{\partial f}{\partial x}\in C`$ ⇒ existencia y unicidad ([L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4), [diap. 8](../Fuentes/Texto/Lec10-es.md#s8)).
- Prolongable a la derecha más allá de $`b`$ ⇔ $`\exists\lim_{t\to b-0}\varphi=\beta`$ y $`(b,\beta)\in G`$; la solución completa es única y abandona todo compacto ([L10, diap. 10](../Fuentes/Texto/Lec10-es.md#s10), [L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4), [diap. 7](../Fuentes/Texto/Lec11a-es.md#s7)).

## Capítulo 3. ED lineales de orden n

- EDL-$`n`$ → sistema $`y'=\mathbb{P}y+\mathbb{Q}`$, la última fila de $`\mathbb{P}`$: $`(-p_n,\dots,-p_1)`$ ⟦T-L11bP09⟧ ([L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9)).
- Wronskiano: dependencia ⇔ $`\mathcal W\equiv0`$ ⇔ $`\mathcal W(t_0)=0`$ (para soluciones) ([L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8)).
- SFS: soluciones con datos iniciales $`e_1,\dots,e_n`$ en $`t_0`$, $`\mathcal W(t_0)=1`$; solución general $`x=\sum c_i\varphi_i`$ ([L12, diap. 14](../Fuentes/Texto/Lec12-es.md#s14), [L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4)).
- Euler: $`p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n`$; una raíz de multiplicidad $`m`$ → $`t^ke^{\lambda_0t}`$, $`k<m`$; un par $`\alpha\pm\beta i`$ → $`e^{\alpha t}\cos\beta t`$, $`e^{\alpha t}\sin\beta t`$ ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8), [diap. 16](../Fuentes/Texto/Lec13-es.md#s16)).
- EDLNH-$`n`$: $`x=\psi+\sum c_iy_i`$ ([L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5)).
- Lagrange: $`\sum\alpha_i'y_i^{(k)}=0`$ ($`k\le n-2`$), $`\sum\alpha_i'y_i^{(n-1)}=q`$; para $`n=2`$: $`\alpha_1'=-\frac{x_2f}{W}`$, $`\alpha_2'=+\frac{x_1f}{W}`$ ⟦M-L14P09⟧ ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7), [diap. 9](../Fuentes/Texto/Lec14-es.md#s9)).

## Capítulo 4. Sistemas lineales de ED

- $`x'=\mathbb{P}(t)x+Q(t)`$: existe solución, $`(a,b)\times\mathbb{R}^n`$ es un dominio de unicidad, soluciones completas en $`(a,b)`$ ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7)).
- $`W=\det(x_1,\dots,x_n)`$: dependencia ⇔ $`W\equiv0`$ ⇔ $`W(t_0)=0`$ ⟦M-L15P14⟧ ([L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11), [diap. 14](../Fuentes/Texto/Lec15-es.md#s14)).
- Matriz fundamental: $`x=\Phi c`$; todas son $`\Phi\mathbb{A}`$, $`\det\mathbb{A}\neq0`$; $`\Phi'=\mathbb{P}\Phi`$ ([L15, diap. 18](../Fuentes/Texto/Lec15-es.md#s18), [diap. 20](../Fuentes/Texto/Lec15-es.md#s20), [diap. 23](../Fuentes/Texto/Lec15-es.md#s23)).
- No homogéneo: $`x=\Phi c+\varphi`$; Lagrange: $`\varphi=\Phi\int\Phi^{-1}Q\,dt`$ ([L15, diap. 24](../Fuentes/Texto/Lec15-es.md#s24), [diap. 26](../Fuentes/Texto/Lec15-es.md#s26)).
- Euler: $`\mathbb{A}\gamma=\lambda\gamma`$, $`\det(\mathbb{A}-\lambda\mathbb{E})=0`$; $`\Phi=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})`$; para un par, $`\mathrm{Re}`$, $`\mathrm{Im}`$ ([L15, diap. 30](../Fuentes/Texto/Lec15-es.md#s30), [diap. 31](../Fuentes/Texto/Lec15-es.md#s31), [diap. 32](../Fuentes/Texto/Lec15-es.md#s32)).
- Ostrogradski–Liouville: $`W(t)=W(t_0)e^{\int_{t_0}^t\mathrm{Sp}\,\mathbb{P}(\tau)d\tau}`$ ⟦T-L16P05⟧; para una EDLH-$`n`$ $`\mathcal W(t)=\mathcal W(t_0)e^{-\int_{t_0}^tp_1dt}`$ ([L16, diap. 11](../Fuentes/Texto/Lec16-es.md#s11), [diap. 13](../Fuentes/Texto/Lec16-es.md#s13)).
