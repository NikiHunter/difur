---
id: Q49
type: exam-question
number: 49
original: Обоснование метода Эйлера.
status: draft
confidence: low
time_to_answer: 8 min
tags:
- exam
- ode/constant-coefficients
---
# Q49. Justificación del método de Euler.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q49 Justificación del método de Euler.md`](<../../../diffeq/es/Preguntas/Q49 Justificación del método de Euler.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Método de Euler para una EDLH-$`n`$ con coeficientes constantes: hallamos las raíces $`p_n(\lambda)`$; a las raíces reales simples les corresponden $`e^{\lambda_it}`$, a una raíz de multiplicidad $`m`$, $`e^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}`$, a un par $`\alpha\pm\beta i`$, $`e^{\alpha t}\cos\beta t`$, $`e^{\alpha t}\sin\beta t`$, y con multiplicidad $`m`$, las mismas funciones multiplicadas por $`t^k`$, $`k<m`$ ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16)). La justificación la dan los lemas 3.3.1–3.3.4 («daremos una serie de enunciados que justifican el método de Euler») ([L13, diap. 3](../Fuentes/Texto/Lec13-es.md#s3), [diap. 8](../Fuentes/Texto/Lec13-es.md#s8), [diap. 11](../Fuentes/Texto/Lec13-es.md#s11), [diap. 12](../Fuentes/Texto/Lec13-es.md#s12)).

## Respuesta detallada

### Definiciones

> **La ecuación del §3 «Método de Euler»**
>
> ```math
> L(x):=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx,\qquad L(x)=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx=0.
> ```
> ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8), [diap. 15](../Fuentes/Texto/Lec13-es.md#s15))
>
> *Bloque de: [Ecuación lineal homogénea con coeficientes constantes](<../Conceptos/Ecuación lineal homogénea con coeficientes constantes.md#def>)*

> **Definición 3.3.1**
>
> $`p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n`$ se llama **polinomio característico**. ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))
>
> *Bloque de: [Polinomio característico](<../Conceptos/Polinomio característico.md#def>)*

### Teorema

> **Lema 3.3.1**
>
> ```math
> x(t)=e^{\lambda t}\ \text{es solución de la EDLH-}n\quad\Leftrightarrow\quad p_n(\lambda)=0.
> ```
> ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))
>
> *Bloque de: [Polinomio característico](<../Conceptos/Polinomio característico.md#thm>)*

> **Lema 3.3.2**
>
> $`\lambda_0`$ es raíz de $`p_n(\lambda)`$ de multiplicidad $`m>1`$ $`\quad\Rightarrow\quad`$ $`e^{\lambda t},te^{\lambda t},\dots,t^{m-1}e^{\lambda t}`$ son soluciones de la EDLH-$`n`$ ⟦A-L13P08⟧. ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))
>
> *Bloque de: [Lema de la raíz múltiple del polinomio característico](<../Conceptos/Lema de la raíz múltiple del polinomio característico.md#thm>)*

> **Lema 3.3.3**
>
> Sea un conjunto de pares distintos $`(k_1,\lambda_1),\dots,(k_m,\lambda_m)`$, donde $`k_i\geqslant0`$.
>
> Entonces las funciones $`t^{k_1}e^{\lambda_1t},\dots,t^{k_m}e^{\lambda_mt}`$ son linealmente independientes en $`\mathbb{R}`$. ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11))
>
> *Bloque de: [Lema de la independencia lineal de los cuasimonomios](<../Conceptos/Lema de la independencia lineal de los cuasimonomios.md#thm>)*

> **Lema 3.3.4**
>
> Sean $`y_1,\dots,y_n`$ un sistema fundamental de soluciones de la EDLH-$`n`$. Supongamos además que $`y_1=\overline{y}_2`$. Pongamos
> ```math
> \psi_1=\frac{y_1+y_2}{2},\qquad\psi_2=\frac{y_1-y_2}{2i}.
> ```
> Entonces $`\psi_1,\psi_2,y_3,\dots,y_n`$ también es un sistema fundamental de soluciones.
>
> Anotación manuscrita: $`y_1(t)=a(t)+ib(t)`$, $`y_2(t)=a(t)-ib(t)`$ $`\Rightarrow`$ $`y_1=\overline{y_2}`$. ([L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12))
>
> *Bloque de: [Sistema fundamental real de soluciones](<../Conceptos/Sistema fundamental real de soluciones.md#thm>)*

### Método

> [!TIP]
> **Justificación del método de Euler (diapositiva)**
>
> 1. Hallamos todas las raíces del polinomio característico $`p_n(\lambda)`$;
> 2. $`\forall i`$ $`\lambda_i\in\mathbb{R}`$ y $`\lambda_1\neq\lambda_2\neq\dots\neq\lambda_n`$. Entonces las funciones $`e^{\lambda_1t},\dots,e^{\lambda_nt}`$ forman un SFS.
> 3. $`\forall i`$ $`\lambda_i\in\mathbb{R}`$ y $`\lambda_0`$ es raíz de multiplicidad $`m>1`$. Entonces las $`m`$ funciones $`e^{\lambda_0t},te^{\lambda_0t},t^2e^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}`$ son soluciones linealmente independientes de la ecuación.
> 4. $`\lambda_0=\alpha\pm\beta i`$ es un par de raíces complejas de $`p_n(\lambda)`$. Entonces las funciones $`e^{\alpha t}\cos(\beta t)`$ y $`e^{\alpha t}\sin(\beta t)`$ son soluciones linealmente independientes de la ecuación.
> 5. $`\lambda_0=\alpha\pm\beta i`$ es un par de raíces complejas de $`p_n(\lambda)`$ de multiplicidad $`m>1`$. Entonces las $`2m`$ funciones $`e^{\alpha t}\cos(\beta t),\ e^{\alpha t}\sin(\beta t),\ te^{\alpha t}\cos(\beta t),\ te^{\alpha t}\sin(\beta t),\ \dots,\ t^{m-1}e^{\alpha t}\cos(\beta t),\ t^{m-1}e^{\alpha t}\sin(\beta t)`$ son soluciones linealmente independientes de la ecuación.
>
> ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16))
>
> *Bloque de: [Método de Euler](<../Conceptos/Método de Euler.md#algo>)*

### Ejemplo

> **Un par de raíces complejas (pizarra)**
>
> ```math
> \lambda_1=\alpha+i\beta:\ e^{\lambda_1t}=e^{(\alpha+i\beta)t}=e^{\alpha t}(\cos\beta t+i\sin\beta t);\qquad
> \lambda_2=\alpha-i\beta:\ e^{\lambda_2t}=e^{(\alpha-i\beta)t}=e^{\alpha t}(\cos\beta t-i\sin\beta t);
> ```
> ```math
> \left.\begin{array}{l}y_1=e^{\alpha t}\cos\beta t+ie^{\alpha t}\sin\beta t\\ y_2=e^{\alpha t}\cos\beta t-ie^{\alpha t}\sin\beta t\end{array}\right\}\Rightarrow\
> \psi_1=\frac{y_1+y_2}{2}=e^{\alpha t}\cos\beta t,\qquad\psi_2=\frac{y_1-y_2}{2i}=e^{\alpha t}\sin\beta t.
> ```
> ([L13, diap. 17](../Fuentes/Texto/Lec13-es.md#s17))
>
> *Bloque de: [Sistema fundamental real de soluciones](<../Conceptos/Sistema fundamental real de soluciones.md#example>)*

Cómo se relacionan los puntos del método con los lemas: véase el bloque «Complemento fuera del material de las clases» en la nota [Método de Euler](<../Conceptos/Método de Euler.md>) ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16)).

> [!IMPORTANT]
> **Puntos 2–5 sin demostración**
>
> En la diapositiva «Justificación del método de Euler» los enunciados se enumeran sin deducción; no se indica la correspondencia «punto — lema», y el punto 5 (raíces complejas múltiples) no se analiza por separado ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16)).

## Esquema de la respuesta (qué decir, por orden)

1. La ecuación y el polinomio característico.
2. Los cinco puntos del método.
3. Los lemas 3.3.1–3.3.4 como justificación.
4. Un par complejo: partes real e imaginaria.
5. Resultado: SFS ⇒ solución general (teorema 3.2.4).

## Qué más pueden preguntar

- Por qué un SFS da todas las soluciones: teorema 3.2.4 ([L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4)).
- Los cuatro casos de raíces ([L13, diap. 15](../Fuentes/Texto/Lec13-es.md#s15)).

## Errores típicos

- El lema 3.3.3 (independencia de los cuasimonomios) no se demuestra en las diapositivas: solo se puede remitir a la idea ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11)).
- Para un par complejo se toman las partes real e imaginaria de $`e^{(\alpha+i\beta)t}`$ ([L13, diap. 17](../Fuentes/Texto/Lec13-es.md#s17)).

## Preguntas relacionadas

- [Q46 Polinomio característico y sus raíces](<Q46 Polinomio característico y sus raíces.md>) — El polinomio característico y sus raíces.
- [Q47 Cuasimonomios y su independencia lineal](<Q47 Cuasimonomios y su independencia lineal.md>) — Cuasimonomios y su independencia lineal.
- [Q48 Sistema fundamental real](<Q48 Sistema fundamental real.md>) — Paso a un SFS real.
- [Q61 Justificación del método de Euler para sistemas lineales](<Q61 Justificación del método de Euler para sistemas lineales.md>) — Justificación del método de Euler para sistemas lineales.

## Tarjetas

#flashcards/ode

- **¿Qué da en el método de Euler un par de raíces $`\alpha\pm\beta i`$ de multiplicidad $`m`$?** — $`2m`$ funciones $`t^ke^{\alpha t}\cos\beta t`$, $`t^ke^{\alpha t}\sin\beta t`$, $`k=0,\dots,m-1`$ ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16))

## Fuentes

- [L13, diap. 3](../Fuentes/Texto/Lec13-es.md#s3) · [transcripción Lec13, diapositiva 3](../Fuentes/Texto/Lec13-es.md#s3)
- [L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4) · [transcripción Lec13, diapositiva 4](../Fuentes/Texto/Lec13-es.md#s4)
- [L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8) · [transcripción Lec13, diapositiva 8](../Fuentes/Texto/Lec13-es.md#s8)
- [L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11) · [transcripción Lec13, diapositiva 11](../Fuentes/Texto/Lec13-es.md#s11)
- [L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12) · [transcripción Lec13, diapositiva 12](../Fuentes/Texto/Lec13-es.md#s12)
- [L13, diap. 15](../Fuentes/Texto/Lec13-es.md#s15) · [transcripción Lec13, diapositiva 15](../Fuentes/Texto/Lec13-es.md#s15)
- [L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16) · [transcripción Lec13, diapositiva 16](../Fuentes/Texto/Lec13-es.md#s16)
- [L13, diap. 17](../Fuentes/Texto/Lec13-es.md#s17) · [transcripción Lec13, diapositiva 17](../Fuentes/Texto/Lec13-es.md#s17)

Notas: [Ecuación lineal homogénea con coeficientes constantes](<../Conceptos/Ecuación lineal homogénea con coeficientes constantes.md>), [Polinomio característico](<../Conceptos/Polinomio característico.md>), [Lema de la raíz múltiple del polinomio característico](<../Conceptos/Lema de la raíz múltiple del polinomio característico.md>), [Lema de la independencia lineal de los cuasimonomios](<../Conceptos/Lema de la independencia lineal de los cuasimonomios.md>), [Sistema fundamental real de soluciones](<../Conceptos/Sistema fundamental real de soluciones.md>), [Método de Euler](<../Conceptos/Método de Euler.md>)
