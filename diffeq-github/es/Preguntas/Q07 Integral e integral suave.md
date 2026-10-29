---
id: Q07
type: exam-question
number: 7
original: Понятия интеграла и гладкого интеграла для уравнения в симметричной форме.
status: draft
confidence: high
time_to_answer: 8 min
tags:
- exam
- ode/symmetric-form
---
# Q07. Los conceptos de integral e integral suave para una ecuación en forma simétrica.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q07 Integral e integral suave.md`](<../../../diffeq/es/Preguntas/Q07 Integral e integral suave.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Una integral de la ecuación $`m\,dx+n\,dy=0`$ es una función $`u\in C^1(G)`$ para la que $`\begin{vmatrix}u_x&u_y\\ m&n\end{vmatrix}\equiv0`$ en $`G`$; la integral es suave si $`|u_x|+|u_y|\neq0`$ en $`G`$ ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19)). Para una integral suave y un punto no singular, la ecuación $`u(x,y)=u(x_0,y_0)`$ tiene solución y da una solución del problema de Cauchy (teorema 1.2.4) ([L2, diap. 20](../Fuentes/Texto/Lec02-es.md#s20)); $`u(x,y)=c`$ es la integral general, y a lo largo de una solución $`u(x,\varphi(x))=const`$ (teorema 1.2.5) ([L2, diap. 24](../Fuentes/Texto/Lec02-es.md#s24)).

## Respuesta detallada

### Definiciones

> **Definición 1.2.5**
>
> Una función $`u(x,y)`$ se llama **integral** de la ecuación (1.2.1) si
> 1. $`u\in C^1(G)`$;
> 2. $`\begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}\equiv0`$ en $`G`$.
>
> ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19))
>
> *Bloque de: [Integral de una ecuación en forma simétrica](<../Conceptos/Integral de una ecuación en forma simétrica.md#def>)*

> **Definición 1.2.6**
>
> Una integral se llama **suave** si
> ```math
> \left|\frac{\partial u}{\partial x}\right|+\left|\frac{\partial u}{\partial y}\right|\neq0\quad\text{en}\quad G.
> ```
> ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19))
>
> *Bloque de: [Integral de una ecuación en forma simétrica](<../Conceptos/Integral de una ecuación en forma simétrica.md#def2>)*

> **Definición 1.2.7**
>
> Sea $`u`$ una integral de la ecuación (1.2.1). La expresión
> ```math
> u(x,y)=c
> ```
> se llama **integral general**. ([L2, diap. 24](../Fuentes/Texto/Lec02-es.md#s24))
>
> *Bloque de: [Integral general](<../Conceptos/Integral general.md#def>)*

### Teorema

> **Teorema 1.2.4**
>
> Sea $`u`$ una integral suave de la ecuación (1.2.1) y sea $`(x_0,y_0)\in G`$ un punto no singular.
>
> Entonces la ecuación
> ```math
> u(x,y)=u(x_0,y_0)
> ```
> tiene solución y su solución
> - o bien puede escribirse como $`y=\varphi(x)`$, donde $`\varphi`$ es solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ para la ecuación (1.2.2);
> - o bien puede escribirse como $`x=\psi(y)`$, donde $`\psi`$ es solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ para la ecuación (1.2.3).
>
> ([L2, diap. 20](../Fuentes/Texto/Lec02-es.md#s20))
>
> *Bloque de: [Teorema de la integral suave](<../Conceptos/Teorema de la integral suave.md#thm>)*

> **Teorema 1.2.5**
>
> Sea $`u`$ una integral de la ecuación (1.2.1) y sea $`y=\varphi(x)`$ una solución de la ecuación (1.2.1) en $`(a,b)`$. Entonces
> ```math
> u(x,\varphi(x))=const,\qquad x\in(a,b).
> ```
> ([L2, diap. 24](../Fuentes/Texto/Lec02-es.md#s24))
>
> *Bloque de: [Integral general](<../Conceptos/Integral general.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

Supongamos (para fijar ideas) que $`\dfrac{\partial u}{\partial y}(x_0,y_0)\neq0`$. Consideremos $`F(x,y)=u(x,y)-u(x_0,y_0)`$.

**Teorema de la función implícita.** (1) $`F\in C^1(V(x_0,y_0))`$, (2) $`F(x_0,y_0)=0`$, (3) $`\dfrac{\partial F}{\partial y}(x_0,y_0)\neq0`$ $`\Rightarrow`$ $`\exists`$ una única $`\varphi(x)`$: $`\varphi\in C^1([a,b])`$, $`(a,b)\ni x_0`$, $`\varphi(x_0)=y_0`$, $`F(x,\varphi(x))=0`$. ⟦T-L02P21⟧

Comprobemos las propiedades (1)–(3) para nuestra función $`F`$: $`u`$ es una integral suave $`\Rightarrow`$ $`u\in C^1(G)`$ $`\Rightarrow`$ $`F(x,y)\in C^1(V(x_0,y_0))`$ $`\Rightarrow`$ (1) ✓; $`F(x_0,y_0)=u(x_0,y_0)-u(x_0,y_0)=0`$ $`\Rightarrow`$ (2) ✓; $`\dfrac{\partial F}{\partial y}(x_0,y_0)=\dfrac{\partial u}{\partial y}(x_0,y_0)\neq0`$ $`\Rightarrow`$ (3) ✓. ([L2, diap. 21](../Fuentes/Texto/Lec02-es.md#s21))

$`\Rightarrow`$ $`\exists\,\varphi(x)`$: $`\varphi(x_0)=y_0`$, $`\varphi\in C^1([a,b])`$, $`(a,b)\ni x_0`$.
```math
u(x,\varphi(x))-u(x_0,y_0)=0\ \Big|\ \frac{d}{dx}
\qquad\Rightarrow\qquad
\frac{\partial u}{\partial x}(x,\varphi(x))+\frac{\partial u}{\partial y}(x,\varphi(x))\cdot\frac{d\varphi}{dx}=0.
```
Hay que comprobar que $`\dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))}`$.

$`u`$ es una integral $`\Rightarrow`$ $`\begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}=\dfrac{\partial u}{\partial x}n-\dfrac{\partial u}{\partial y}m\equiv0`$. ([L2, diap. 22](../Fuentes/Texto/Lec02-es.md#s22))

```math
\begin{cases}\dfrac{\partial u}{\partial x}(x,\varphi(x))+\dfrac{\partial u}{\partial y}(x,\varphi(x))\dfrac{d\varphi}{dx}=0\\[2mm] \dfrac{\partial u}{\partial x}n=\dfrac{\partial u}{\partial y}m\end{cases}
\ \Downarrow\ \
\frac{\partial u}{\partial x}=\frac{\partial u}{\partial y}\cdot\frac{m}{n}
```
(en esta línea se ha corregido el signo — ⟦T-L02P23⟧)
```math
\frac{\partial u}{\partial y}\cdot\frac mn+\frac{\partial u}{\partial y}\cdot\frac{d\varphi}{dx}=0
\ \Rightarrow\ \underbrace{\frac{\partial u}{\partial y}}_{\neq0}\left(\frac mn+\frac{d\varphi}{dx}\right)=0
\ \Rightarrow\ \frac{d\varphi}{dx}+\frac{m(x,\varphi(x))}{n(x,\varphi(x))}=0
\ \Rightarrow\ \frac{d\varphi}{dx}=-\frac{m(x,\varphi(x))}{n(x,\varphi(x))}. \ ∎
```
([L2, diap. 23](../Fuentes/Texto/Lec02-es.md#s23))

*Bloque de: [Teorema de la integral suave](<../Conceptos/Teorema de la integral suave.md#proof>)*

</details>

> [!IMPORTANT]
> **La demostración del teorema 1.2.5 no aparece en las diapositivas**
>
> Solo se da el enunciado ([L2, diap. 24](../Fuentes/Texto/Lec02-es.md#s24)).

## Esquema de la respuesta (qué decir, por orden)

1. Definición 1.2.5: $`u\in C^1(G)`$ y el determinante ≡ 0.
2. Definición 1.2.6: integral suave.
3. El teorema 1.2.4 y su demostración mediante el teorema de la función implícita.
4. La integral general y el teorema 1.2.5 (sin demostración en las diapositivas).

## Qué más pueden preguntar

- La integral de una ecuación con variables separadas es suave (teorema 1.3.1) ([L3, diap. 5](../Fuentes/Texto/Lec03-es.md#s5)).
- La integral de una ecuación exacta (teorema 1.3.2) ([L3, diap. 8](../Fuentes/Texto/Lec03-es.md#s8)).

## Errores típicos

- La suavidad significa $`|u_x|+|u_y|\neq0`$, no solo $`u\in C^1`$ ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19)).
- La demostración del teorema 1.2.4 en las pizarras tiene dos lapsus — ⟦T-L02P21⟧ (la condición $`\neq0`$) y ⟦T-L02P23⟧ (un signo menos sobrante) ([L2, diap. 21](../Fuentes/Texto/Lec02-es.md#s21), [diap. 23](../Fuentes/Texto/Lec02-es.md#s23)).

## Preguntas relacionadas

- [Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular](<Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular.md>) — ED de primer orden en forma simétrica. Solución del problema de Cauchy. Punto singular.
- [Q06 Existencia y unicidad para ecuaciones en forma simétrica](<Q06 Existencia y unicidad para ecuaciones en forma simétrica.md>) — Teoremas de existencia y unicidad de la solución del problema de Cauchy para una ED de primer orden en forma simétrica.
- [Q08 Ecuaciones con variables separadas](<Q08 Ecuaciones con variables separadas.md>) — Ecuaciones con variables separadas.
- [Q10 Ecuaciones exactas](<Q10 Ecuaciones exactas.md>) — Ecuaciones exactas.

## Tarjetas

#flashcards/ode

- **¿Qué se llama integral de la ecuación $`m\,dx+n\,dy=0`$?** — $`u\in C^1(G)`$ y $`\begin{vmatrix}u_x&u_y\\ m&n\end{vmatrix}\equiv0`$ en $`G`$ ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19))
- **¿Cuándo se dice que una integral es suave?** — Si $`|u_x|+|u_y|\neq0`$ en $`G`$ ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19))
- **¿Qué afirma el teorema 1.2.4?** — Para una integral suave y un $`(x_0,y_0)`$ no singular, la ecuación $`u(x,y)=u(x_0,y_0)`$ tiene solución: $`y=\varphi(x)`$ o $`x=\psi(y)`$ es solución del problema de Cauchy ([L2, diap. 20](../Fuentes/Texto/Lec02-es.md#s20))

## Fuentes

- [L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19) · [transcripción Lec02, diapositiva 19](../Fuentes/Texto/Lec02-es.md#s19)
- [L2, diap. 20](../Fuentes/Texto/Lec02-es.md#s20) · [transcripción Lec02, diapositiva 20](../Fuentes/Texto/Lec02-es.md#s20)
- [L2, diap. 21](../Fuentes/Texto/Lec02-es.md#s21) · [transcripción Lec02, diapositiva 21](../Fuentes/Texto/Lec02-es.md#s21)
- [L2, diap. 22](../Fuentes/Texto/Lec02-es.md#s22) · [transcripción Lec02, diapositiva 22](../Fuentes/Texto/Lec02-es.md#s22)
- [L2, diap. 23](../Fuentes/Texto/Lec02-es.md#s23) · [transcripción Lec02, diapositiva 23](../Fuentes/Texto/Lec02-es.md#s23)
- [L2, diap. 24](../Fuentes/Texto/Lec02-es.md#s24) · [transcripción Lec02, diapositiva 24](../Fuentes/Texto/Lec02-es.md#s24)
- [L3, diap. 5](../Fuentes/Texto/Lec03-es.md#s5) · [transcripción Lec03, diapositiva 5](../Fuentes/Texto/Lec03-es.md#s5)
- [L3, diap. 8](../Fuentes/Texto/Lec03-es.md#s8) · [transcripción Lec03, diapositiva 8](../Fuentes/Texto/Lec03-es.md#s8)

Notas: [Integral de una ecuación en forma simétrica](<../Conceptos/Integral de una ecuación en forma simétrica.md>), [Integral general](<../Conceptos/Integral general.md>), [Teorema de la integral suave](<../Conceptos/Teorema de la integral suave.md>)
