---
id: Q47
type: exam-question
number: 47
original: Квазиодночлены и их линейная независимость.
status: draft
confidence: low
time_to_answer: 3 min
tags:
- exam
- ode/constant-coefficients
---
# Q47. Cuasimonomios y su independencia lineal.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q47 Cuasimonomios y su independencia lineal.md`](<../../../diffeq/es/Preguntas/Q47 Cuasimonomios y su independencia lineal.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Un cuasimonomio es una función $`t^ke^{\lambda t}`$ ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11)). Lema 3.3.3: para un conjunto de pares distintos $`(k_1,\lambda_1),\dots,(k_m,\lambda_m)`$, $`k_i\ge0`$, las funciones $`t^{k_1}e^{\lambda_1t},\dots,t^{k_m}e^{\lambda_mt}`$ son linealmente independientes en $`\mathbb{R}`$; la idea de la demostración es la inducción sobre el número de valores distintos $`\lambda`$ del conjunto ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11)).

## Respuesta detallada

### Definiciones

> **Definición 3.3.2**
>
> Una función $`t^ke^{\lambda t}`$ se llama **cuasimonomio**. ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11))
>
> *Bloque de: [Cuasimonomio](../Conceptos/Cuasimonomio.md#def)*

### Teorema

> **Lema 3.3.3**
>
> Sea un conjunto de pares distintos $`(k_1,\lambda_1),\dots,(k_m,\lambda_m)`$, donde $`k_i\geqslant0`$.
>
> Entonces las funciones $`t^{k_1}e^{\lambda_1t},\dots,t^{k_m}e^{\lambda_mt}`$ son linealmente independientes en $`\mathbb{R}`$. ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11))
>
> *Bloque de: [Lema de la independencia lineal de los cuasimonomios](<../Conceptos/Lema de la independencia lineal de los cuasimonomios.md#thm>)*

### Demostración

> [!TIP]
> **Idea de la demostración (anotación manuscrita)**
>
> Inducción sobre el número $`S`$, igual al número de valores distintos de $`\lambda`$ en el conjunto. ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11))
>
> *Bloque de: [Lema de la independencia lineal de los cuasimonomios](<../Conceptos/Lema de la independencia lineal de los cuasimonomios.md#idea>)*

> [!IMPORTANT]
> **Demostración del lema 3.3.3**
>
> Solo se da la idea: inducción sobre el número $`S`$ de $`\lambda`$ distintos del conjunto ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11)).

## Esquema de la respuesta (qué decir, por orden)

1. Definición 3.3.2.
2. De dónde salen: una raíz $`\lambda_i`$ de multiplicidad $`k_i`$.
3. Lema 3.3.3.
4. La idea de la demostración (inducción sobre el número de $`\lambda`$ distintos).

## Qué más pueden preguntar

- De dónde salen los cuasimonomios: una raíz $`\lambda_i`$ de multiplicidad $`k_i`$ da $`e^{\lambda_it},\dots,t^{k_i-1}e^{\lambda_it}`$ ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11)).
- El lema 3.3.2 sobre una raíz múltiple ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8)).

## Errores típicos

- Los pares $`(k_i,\lambda_i)`$ son distintos, $`k_i\geqslant0`$ (la capa de texto del PDF da «$`k_i>0`$», la imagen muestra $`\geqslant`$) ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11)).

## Preguntas relacionadas

- [Q46 Polinomio característico y sus raíces](<Q46 Polinomio característico y sus raíces.md>) — El polinomio característico y sus raíces.
- [Q49 Justificación del método de Euler](<Q49 Justificación del método de Euler.md>) — Justificación del método de Euler.

## Tarjetas

#flashcards/ode

- **¿Lema 3.3.3 de los cuasimonomios?** — Para pares distintos $`(k_i,\lambda_i)`$, $`k_i\ge0`$, las funciones $`t^{k_i}e^{\lambda_it}`$ son linealmente independientes en $`\mathbb{R}`$ ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11))

## Fuentes

- [L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8) · [transcripción Lec13, diapositiva 8](../Fuentes/Texto/Lec13-es.md#s8)
- [L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11) · [transcripción Lec13, diapositiva 11](../Fuentes/Texto/Lec13-es.md#s11)

Notas: [Cuasimonomio](../Conceptos/Cuasimonomio.md), [Lema de la independencia lineal de los cuasimonomios](<../Conceptos/Lema de la independencia lineal de los cuasimonomios.md>)
