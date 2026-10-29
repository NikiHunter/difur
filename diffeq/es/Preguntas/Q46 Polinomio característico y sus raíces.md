---
type: exam-question
id: Q46
number: 46
original: "Характеристический многочлен и его корни."
topic: "[[Polinomio característico]]"
tags: [exam, ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=3]]", "[[Lec13-es#^s3]]", "[[Lec13.pdf#page=8]]", "[[Lec13-es#^s8]]", "[[Lec13.pdf#page=9]]", "[[Lec13-es#^s9]]", "[[Lec13.pdf#page=10]]", "[[Lec13-es#^s10]]", "[[Lec13.pdf#page=12]]", "[[Lec13-es#^s12]]", "[[Lec13.pdf#page=15]]", "[[Lec13-es#^s15]]", "[[Lec13.pdf#page=16]]", "[[Lec13-es#^s16]]"]
prereqs: ["[[Ecuación lineal homogénea con coeficientes constantes]]", "[[Polinomio característico]]", "[[Lema de la raíz múltiple del polinomio característico]]"]
status: draft
confidence: medium
time_to_answer: "6 min"
---
# Q46. El polinomio característico y sus raíces.

> [!abstract] Respuesta en 30 segundos
> Para $L(x)=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx$ (coeficientes constantes) $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$, donde $p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n$ es el polinomio característico; lema 3.3.1: $e^{\lambda t}$ es solución $\Leftrightarrow$ $p_n(\lambda)=0$; lema 3.3.2: a una raíz $\lambda_0$ de multiplicidad $m>1$ le corresponden las soluciones $e^{\lambda_0t},te^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}$ ([[Lec13.pdf#page=8|L13, diap. 8]]). Las raíces pueden ser simples o múltiples, reales o complejas: cuatro casos ([[Lec13.pdf#page=15|L13, diap. 15]]).

## Respuesta detallada

### Definiciones

![[Ecuación lineal homogénea con coeficientes constantes#^def]]

![[Polinomio característico#^def]]

### Teorema

![[Polinomio característico#^thm]]

![[Lema de la raíz múltiple del polinomio característico#^thm]]

### Demostración

![[Lema de la raíz múltiple del polinomio característico#^proof]]

### Ejemplo

![[Polinomio característico#^cases]]

> [!gap] Demostración del lema 3.3.1
> Sobre el lema solo se escribe la identidad $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$ ([[Lec13.pdf#page=8|L13, diap. 8]]).

## Esquema de la respuesta (qué decir, por orden)

1. Una ecuación con coeficientes constantes, $L(e^{\lambda t})$.
2. La definición 3.3.1 y el lema 3.3.1.
3. Lema 3.3.2: derivación respecto a $\lambda$, la fórmula de Leibniz.
4. Una raíz múltiple: $p_n=p_n'=\dots=p_n^{(m-1)}=0$ en $\lambda_0$.
5. Los cuatro casos de raíces.

## Qué más pueden preguntar

- Raíces complejas: los enunciados de los lemas 3.3.1–3.3.3 siguen siendo válidos ([[Lec13.pdf#page=12|L13, diap. 12]]).
- El método de Euler según las raíces — Q49 ([[Lec13.pdf#page=16|L13, diap. 16]]).

## Errores típicos

- En el lema 3.3.2 las funciones deberían llevar $\lambda_0$ ⟦A-L13P08⟧ ([[Lec13.pdf#page=8|L13, diap. 8]]).
- Que los coeficientes son constantes solo se indica en el objetivo de la lección ⟦A-L13P08⟧ ([[Lec13.pdf#page=3|L13, diap. 3]]).

## Preguntas relacionadas

- [[Q47 Cuasimonomios y su independencia lineal]] — Cuasimonomios y su independencia lineal.
- [[Q48 Sistema fundamental real]] — Paso a un SFS real.
- [[Q49 Justificación del método de Euler]] — Justificación del método de Euler.

## Tarjetas

#flashcards/ode

¿Polinomio característico de una EDLH-$n$ con coeficientes constantes?::$p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n$; $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$ ([[Lec13.pdf#page=8|L13, diap. 8]])
¿Qué soluciones da una raíz $\lambda_0$ de multiplicidad $m$?::$e^{\lambda_0t},te^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}$ (lema 3.3.2) ([[Lec13.pdf#page=8|L13, diap. 8]])

## Fuentes

- [[Lec13.pdf#page=3|L13, diap. 3]] · [[Lec13-es#^s3|transcripción Lec13, diapositiva 3]]
- [[Lec13.pdf#page=8|L13, diap. 8]] · [[Lec13-es#^s8|transcripción Lec13, diapositiva 8]]
- [[Lec13.pdf#page=9|L13, diap. 9]] · [[Lec13-es#^s9|transcripción Lec13, diapositiva 9]]
- [[Lec13.pdf#page=10|L13, diap. 10]] · [[Lec13-es#^s10|transcripción Lec13, diapositiva 10]]
- [[Lec13.pdf#page=12|L13, diap. 12]] · [[Lec13-es#^s12|transcripción Lec13, diapositiva 12]]
- [[Lec13.pdf#page=15|L13, diap. 15]] · [[Lec13-es#^s15|transcripción Lec13, diapositiva 15]]
- [[Lec13.pdf#page=16|L13, diap. 16]] · [[Lec13-es#^s16|transcripción Lec13, diapositiva 16]]

Notas: [[Ecuación lineal homogénea con coeficientes constantes]], [[Polinomio característico]], [[Lema de la raíz múltiple del polinomio característico]]
