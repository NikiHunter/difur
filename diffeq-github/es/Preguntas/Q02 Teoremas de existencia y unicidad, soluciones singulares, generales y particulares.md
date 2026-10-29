---
id: Q02
type: exam-question
number: 2
original: Теоремы существования и единственности (формулировки). Особые, общие и частные решения.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/first-order
- ode/peano
---
# Q02. Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares.md`](<../../../diffeq/es/Preguntas/Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Existencia: por el teorema de Peano, para $`f\in C(G)`$ el problema de Cauchy tiene solución para todo punto $`(x_0,y_0)\in G`$ ([L1, diap. 11](../Fuentes/Texto/Lec01-es.md#s11)). Unicidad: para $`f,\frac{\partial f}{\partial y}\in C(G)`$ todo punto $`G`$ es un punto de unicidad (teorema 1.1.2) ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12)). Una solución singular es una solución ninguno de cuyos puntos de la gráfica es un punto de unicidad; una solución general $`\Phi(x,c)`$ es una familia de soluciones de la que se puede extraer la solución de cualquier problema de Cauchy; $`\Phi(x,c_0)`$ es una solución particular ([L1, diap. 14](../Fuentes/Texto/Lec01-es.md#s14)).

## Respuesta detallada

### Definiciones

> **Definición 1.1.5**
>
> Un punto $`(x_0,y_0)`$ se llama **punto de unicidad** de la ecuación (1.1.1) si para cualesquiera dos soluciones $`y_1(x)`$ y $`y_2(x)`$ del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ existe un intervalo $`(\alpha,\beta)\ni x_0`$ tal que
> ```math
> y_1(x)\equiv y_2(x)\quad\text{en}\quad(\alpha,\beta).
> ```
> ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12))
>
> *Bloque de: [Punto de unicidad](<../Conceptos/Punto de unicidad.md#def>)*

> **Definición 1.1.6**
>
> Una solución $`y(x)`$ en $`(a,b)`$ se llama **solución singular** si para $`\forall x\in(a,b)`$ el punto $`(x,y(x))`$ no es un punto de unicidad. ([L1, diap. 14](../Fuentes/Texto/Lec01-es.md#s14))
>
> *Bloque de: [Solución singular](<../Conceptos/Solución singular.md#def>)*

> **Definición 1.1.7**
>
> $`\Phi(x,c)`$ se llama **solución general** en $`G`$ si
> 1. para todo $`c`$ fijo, $`\Phi(x,c)`$ es solución;
> 2. $`\forall(x_0,y_0)\in G`$ existe $`c_0`$ tal que $`\Phi(x,c_0)`$ es solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$.
>
> ([L1, diap. 14](../Fuentes/Texto/Lec01-es.md#s14))
>
> *Bloque de: [Solución general](<../Conceptos/Solución general.md#def>)*

> **Solución particular**
>
> Si hay una solución general, entonces $`\Phi(x,c_0)`$ es una **solución particular**. ([L1, diap. 14](../Fuentes/Texto/Lec01-es.md#s14))
>
> *Bloque de: [Solución general](<../Conceptos/Solución general.md#def2>)*

### Teorema

> **Teorema 1.1.1 (Peano) — enunciado de la lección 1**
>
> Sean dados $`\dfrac{dy}{dx}=f(x,y)`$, $`f\in C(G)`$. Entonces para todo punto $`(x_0,y_0)\in G`$ existe una solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$. ([L1, diap. 11](../Fuentes/Texto/Lec01-es.md#s11))
>
> *Bloque de: [Teorema de Peano](<../Conceptos/Teorema de Peano.md#thm>)*

> **Teorema 1.1.2 (de unicidad)**
>
> Sea $`y'=f(x,y)`$. Si $`f,\ \dfrac{\partial f}{\partial y}\in C(G)`$, entonces $`\forall(x_0,y_0)\in G`$ es un punto de unicidad. ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12))
>
> *Bloque de: [Teorema de unicidad para EDO de primer orden](<../Conceptos/Teorema de unicidad para EDO de primer orden.md#thm>)*

### Ejemplo

> **Ejemplo (pizarra)**
>
> $`f(x,y)=2\sqrt{y}`$, $`y'=2\sqrt{y}`$, $`f\in C(\mathbb{R}^2_x\times\mathbb{R}^2_{\ge0,y})`$ ⟦A-L01P13⟧.
> ```math
> y_1(x)=0,\ x\in\mathbb{R};\qquad y_2(x)=(x-c)^2,\ x\in(c,+\infty);\qquad
> y_3(x)=\begin{cases}0,&x\le0,\\ x^2,&x>0.\end{cases}
> ```
> $`(x^0,y^0)=(0,0)`$ **no es un punto de unicidad**.
>
> $`f(x,y)=2\sqrt{y}\ \Rightarrow\ \dfrac{\partial f}{\partial y}=\dfrac{1}{\sqrt{y}}`$ es discontinua en $`y=0`$. ([L1, diap. 13](../Fuentes/Texto/Lec01-es.md#s13))
>
> *Bloque de: [Ejemplo — falta de unicidad para y′ = 2√y](<../Ejemplos/Ejemplo — falta de unicidad para y′ = 2√y.md#example>)*

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema de Peano y su sentido geométrico.
2. La definición de punto de unicidad.
3. Teorema de unicidad 1.1.2: las condiciones $`f,\ \partial f/\partial y\in C(G)`$.
4. El ejemplo $`y'=2\sqrt y`$: dónde falla la unicidad y por qué.
5. Las definiciones de solución singular, general y particular.

## Qué más pueden preguntar

- El sentido geométrico del teorema de Peano: todo el dominio $`G`$ está cubierto por curvas integrales ([L1, diap. 11](../Fuentes/Texto/Lec01-es.md#s11)).
- El teorema de Peano en la forma 1.4.1 para $`\frac{dx}{dt}=f(t,x)`$ y su demostración — Q13–Q19 ([L4, diap. 7](../Fuentes/Texto/Lec04-es.md#s7)).
- Por qué no hay unicidad en el ejemplo: $`\frac{\partial f}{\partial y}=\frac1{\sqrt y}`$ es discontinua en $`y=0`$ ([L1, diap. 13](../Fuentes/Texto/Lec01-es.md#s13)).

## Errores típicos

- Para la unicidad hace falta la continuidad tanto de $`f`$ como de $`\frac{\partial f}{\partial y}`$ ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12)).
- La solución particular solo está definida cuando hay una general ([L1, diap. 14](../Fuentes/Texto/Lec01-es.md#s14)).

## Preguntas relacionadas

- [Q01 EDO de primer orden, solución, curva integral, problema de Cauchy](<Q01 EDO de primer orden, solución, curva integral, problema de Cauchy.md>) — EDO de primer orden resuelta respecto a la derivada. Concepto de solución. Curva integral, problema de Cauchy.
- [Q13 Teorema de Peano y lema de la ecuación integral equivalente](<Q13 Teorema de Peano y lema de la ecuación integral equivalente.md>) — Teorema de Peano. Lema de la ecuación integral equivalente.
- [Q33 Teorema de unicidad](<Q33 Teorema de unicidad.md>) — Teorema de unicidad.
- [Q34 Teorema de existencia y unicidad](<Q34 Teorema de existencia y unicidad.md>) — Teorema de existencia y unicidad.

## Tarjetas

#flashcards/ode

- **¿Enunciado del teorema de Peano (1.1.1)?** — $`y'=f(x,y)`$, $`f\in C(G)`$ ⇒ para todo $`(x_0,y_0)\in G`$ el problema de Cauchy tiene solución ([L1, diap. 11](../Fuentes/Texto/Lec01-es.md#s11))
- **¿Teorema de unicidad 1.1.2?** — Si $`f,\ \partial f/\partial y\in C(G)`$, entonces todo punto $`G`$ es un punto de unicidad ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12))
- **¿Qué es una solución singular?** — Una solución en $`(a,b)`$ ninguno de cuyos puntos $`(x,y(x))`$ es un punto de unicidad ([L1, diap. 14](../Fuentes/Texto/Lec01-es.md#s14))

## Fuentes

- [L1, diap. 11](../Fuentes/Texto/Lec01-es.md#s11) · [transcripción Lec01, diapositiva 11](../Fuentes/Texto/Lec01-es.md#s11)
- [L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12) · [transcripción Lec01, diapositiva 12](../Fuentes/Texto/Lec01-es.md#s12)
- [L1, diap. 13](../Fuentes/Texto/Lec01-es.md#s13) · [transcripción Lec01, diapositiva 13](../Fuentes/Texto/Lec01-es.md#s13)
- [L1, diap. 14](../Fuentes/Texto/Lec01-es.md#s14) · [transcripción Lec01, diapositiva 14](../Fuentes/Texto/Lec01-es.md#s14)
- [L4, diap. 7](../Fuentes/Texto/Lec04-es.md#s7) · [transcripción Lec04, diapositiva 7](../Fuentes/Texto/Lec04-es.md#s7)

Notas: [Punto de unicidad](<../Conceptos/Punto de unicidad.md>), [Solución singular](<../Conceptos/Solución singular.md>), [Solución general](<../Conceptos/Solución general.md>), [Teorema de Peano](<../Conceptos/Teorema de Peano.md>), [Teorema de unicidad para EDO de primer orden](<../Conceptos/Teorema de unicidad para EDO de primer orden.md>), [Ejemplo — falta de unicidad para y′ = 2√y](<../Ejemplos/Ejemplo — falta de unicidad para y′ = 2√y.md>)
