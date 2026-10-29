---
type: exam-question
id: Q49
number: 49
original: "Обоснование метода Эйлера."
topic: "[[Método de Euler]]"
tags: [exam, ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=3]]", "[[Lec13-es#^s3]]", "[[Lec13.pdf#page=4]]", "[[Lec13-es#^s4]]", "[[Lec13.pdf#page=8]]", "[[Lec13-es#^s8]]", "[[Lec13.pdf#page=11]]", "[[Lec13-es#^s11]]", "[[Lec13.pdf#page=12]]", "[[Lec13-es#^s12]]", "[[Lec13.pdf#page=15]]", "[[Lec13-es#^s15]]", "[[Lec13.pdf#page=16]]", "[[Lec13-es#^s16]]", "[[Lec13.pdf#page=17]]", "[[Lec13-es#^s17]]"]
prereqs: ["[[Ecuación lineal homogénea con coeficientes constantes]]", "[[Polinomio característico]]", "[[Lema de la raíz múltiple del polinomio característico]]", "[[Lema de la independencia lineal de los cuasimonomios]]", "[[Sistema fundamental real de soluciones]]", "[[Método de Euler]]"]
status: draft
confidence: low
time_to_answer: "8 min"
---
# Q49. Justificación del método de Euler.

> [!abstract] Respuesta en 30 segundos
> Método de Euler para una EDLH-$n$ con coeficientes constantes: hallamos las raíces $p_n(\lambda)$; a las raíces reales simples les corresponden $e^{\lambda_it}$, a una raíz de multiplicidad $m$, $e^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}$, a un par $\alpha\pm\beta i$, $e^{\alpha t}\cos\beta t$, $e^{\alpha t}\sin\beta t$, y con multiplicidad $m$, las mismas funciones multiplicadas por $t^k$, $k<m$ ([[Lec13.pdf#page=16|L13, diap. 16]]). La justificación la dan los lemas 3.3.1–3.3.4 («daremos una serie de enunciados que justifican el método de Euler») ([[Lec13.pdf#page=3|L13, diap. 3]], [[Lec13.pdf#page=8|diap. 8]], [[Lec13.pdf#page=11|diap. 11]], [[Lec13.pdf#page=12|diap. 12]]).

## Respuesta detallada

### Definiciones

![[Ecuación lineal homogénea con coeficientes constantes#^def]]

![[Polinomio característico#^def]]

### Teorema

![[Polinomio característico#^thm]]

![[Lema de la raíz múltiple del polinomio característico#^thm]]

![[Lema de la independencia lineal de los cuasimonomios#^thm]]

![[Sistema fundamental real de soluciones#^thm]]

### Método

![[Método de Euler#^algo]]

### Ejemplo

![[Sistema fundamental real de soluciones#^example]]

Cómo se relacionan los puntos del método con los lemas: véase el bloque «Complemento fuera del material de las clases» en la nota [[Método de Euler]] ([[Lec13.pdf#page=16|L13, diap. 16]]).

> [!gap] Puntos 2–5 sin demostración
> En la diapositiva «Justificación del método de Euler» los enunciados se enumeran sin deducción; no se indica la correspondencia «punto — lema», y el punto 5 (raíces complejas múltiples) no se analiza por separado ([[Lec13.pdf#page=16|L13, diap. 16]]).

## Esquema de la respuesta (qué decir, por orden)

1. La ecuación y el polinomio característico.
2. Los cinco puntos del método.
3. Los lemas 3.3.1–3.3.4 como justificación.
4. Un par complejo: partes real e imaginaria.
5. Resultado: SFS ⇒ solución general (teorema 3.2.4).

## Qué más pueden preguntar

- Por qué un SFS da todas las soluciones: teorema 3.2.4 ([[Lec13.pdf#page=4|L13, diap. 4]]).
- Los cuatro casos de raíces ([[Lec13.pdf#page=15|L13, diap. 15]]).

## Errores típicos

- El lema 3.3.3 (independencia de los cuasimonomios) no se demuestra en las diapositivas: solo se puede remitir a la idea ([[Lec13.pdf#page=11|L13, diap. 11]]).
- Para un par complejo se toman las partes real e imaginaria de $e^{(\alpha+i\beta)t}$ ([[Lec13.pdf#page=17|L13, diap. 17]]).

## Preguntas relacionadas

- [[Q46 Polinomio característico y sus raíces]] — El polinomio característico y sus raíces.
- [[Q47 Cuasimonomios y su independencia lineal]] — Cuasimonomios y su independencia lineal.
- [[Q48 Sistema fundamental real]] — Paso a un SFS real.
- [[Q61 Justificación del método de Euler para sistemas lineales]] — Justificación del método de Euler para sistemas lineales.

## Tarjetas

#flashcards/ode

¿Qué da en el método de Euler un par de raíces $\alpha\pm\beta i$ de multiplicidad $m$?::$2m$ funciones $t^ke^{\alpha t}\cos\beta t$, $t^ke^{\alpha t}\sin\beta t$, $k=0,\dots,m-1$ ([[Lec13.pdf#page=16|L13, diap. 16]])

## Fuentes

- [[Lec13.pdf#page=3|L13, diap. 3]] · [[Lec13-es#^s3|transcripción Lec13, diapositiva 3]]
- [[Lec13.pdf#page=4|L13, diap. 4]] · [[Lec13-es#^s4|transcripción Lec13, diapositiva 4]]
- [[Lec13.pdf#page=8|L13, diap. 8]] · [[Lec13-es#^s8|transcripción Lec13, diapositiva 8]]
- [[Lec13.pdf#page=11|L13, diap. 11]] · [[Lec13-es#^s11|transcripción Lec13, diapositiva 11]]
- [[Lec13.pdf#page=12|L13, diap. 12]] · [[Lec13-es#^s12|transcripción Lec13, diapositiva 12]]
- [[Lec13.pdf#page=15|L13, diap. 15]] · [[Lec13-es#^s15|transcripción Lec13, diapositiva 15]]
- [[Lec13.pdf#page=16|L13, diap. 16]] · [[Lec13-es#^s16|transcripción Lec13, diapositiva 16]]
- [[Lec13.pdf#page=17|L13, diap. 17]] · [[Lec13-es#^s17|transcripción Lec13, diapositiva 17]]

Notas: [[Ecuación lineal homogénea con coeficientes constantes]], [[Polinomio característico]], [[Lema de la raíz múltiple del polinomio característico]], [[Lema de la independencia lineal de los cuasimonomios]], [[Sistema fundamental real de soluciones]], [[Método de Euler]]
