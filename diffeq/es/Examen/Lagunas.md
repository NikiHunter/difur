---
type: lagunas
part: [1, 2]
status: abierto
---
# Lagunas en la base de demostraciones

Aquí se registra lo que **no está en las fuentes procesadas**. Está prohibido presentar material ausente como contenido de las clases.

> [!gap] Falta la lista de preguntas de examen
> La lista oficial de preguntas está en el archivo `Вопросы к экзамену.docx` **en la segunda parte del archivo comprimido**. Por indicación del usuario, el segundo archivo y este fichero no se leyeron en esta pasada. No se ha formulado ni respondido ninguna pregunta. Véase [[Registro de incidencias]].

> [!gap] Las lecciones 10–16 no están procesadas
> Los ocho PDF de la segunda parte (`ode25_26_lecture_10_notes.pdf` … `ode25_26_lecture_16_notes.pdf`, la lección 11 en dos archivos) figuran en [[Manifiesto de fuentes|MANIFEST]], pero no se extrajeron ni se leyeron. Por ahora no se admite ninguna afirmación sobre su contenido.

> [!gap] Las respuestas escritas del examen no están redactadas
> La etapa 3 (las notas de `Preguntas/` con bloques `![[…#^…]]` incrustados) no ha empezado: no hay lista de preguntas ni etapa 2 (las notas atómicas de `Conceptos/` y `Ejemplos/`). El formato del examen es **escrito** (confirmado por el usuario).

> [!gap] ⟦G-L06P04⟧ Una página sin texto
> La página 4 del archivo `Lec06.pdf` no contiene texto extraíble. Su contenido solo está disponible en el PDF incrustado; la transcripción está vacía. Véase [[Lec06-es#^s4|Lec06, diapositiva 4]].

> [!warning] Datos estándar ajenos al curso
> Si para preparar las respuestas hace falta un dato que no está en ninguna diapositiva, debe marcarse como `> [!external]` (con la indicación `needs-check`) y no atribuirse a las clases. En la parte actual no hay inserciones de este tipo.

---

# Actualización tras la importación de la parte 2 y la etapa 2

> [!note] Estado de los puntos anteriores
> Los puntos «Falta la lista de preguntas de examen», «Las lecciones 10–16 no están procesadas» y «Las respuestas escritas no están redactadas» describen el estado tras la parte 1 y están **cerrados**: las preguntas se han leído (63 puntos, véase [[Manifiesto de fuentes|MANIFEST]]), las lecciones 10–16 están transcritas y la etapa 2 está hecha. El punto `⟦G-L06P04⟧` está cerrado: la página es la portada del capítulo 2 (véase [[Registro de incidencias]]).

## Lagunas en la base de demostraciones de las diapositivas (etapa 2)

A continuación figuran los puntos donde las diapositivas **no tienen demostración o les falta un paso del razonamiento**. En las notas se marcan con el callout `[!gap]`; en las respuestas a las preguntas no se inventa lo que falta. La lista se genera automáticamente a partir de las notas de `Conceptos/` y `Ejemplos/`.

| Nota | Laguna | Detalles |
|---|---|---|
| [[Lema de Arzelà–Ascoli]] | La demostración del lema de Arzelà–Ascoli no se da en las diapositivas | El lema se usa como un hecho dado en la demostración del [[Teorema de Peano\|teorema de Peano]]. |
| [[Lema de la derivada de un determinante]] | El último paso no se desarrolla | La pizarra no dice explícitamente que el $k$-ésimo grupo de términos del paréntesis es el desarrollo del determinante con la fila $k$-ésima derivada. |
| [[Lema de la independencia lineal de los cuasimonomios]] | La demostración del lema 3.3.3 no se da en las diapositivas | Solo se da la idea (inducción sobre el número de $\lambda$ distintos); no se desarrollan ni la base ni el paso de inducción. |
| [[Lema de las ecuaciones integrales equivalentes para sistemas]] | La demostración del lema 2.4.1 no se da en las diapositivas | Para una ecuación escalar el mismo enunciado se demuestra en el [[Lema de la ecuación integral equivalente\|lema 1.4.1]]; para sistemas las diapositivas no tienen una demostración aparte. |
| [[Ecuación lineal de primer orden]] | La fórmula de la solución del problema de Cauchy no se deduce en las diapositivas | En las pizarras solo se deduce la fórmula de la solución general; la del problema de Cauchy se da sin deducción. |
| [[Método de Lagrange]] | La resolubilidad del sistema para $\alpha_i'$ no se discute en las diapositivas | Las diapositivas no explican por qué el sistema del teorema 3.4.2 tiene solución. |
| [[Método de Euler para sistemas lineales]] | Qué no se demuestra en el método de Euler para sistemas | - Caso 1: no se demuestra la independencia lineal de las columnas $\gamma_ie^{\lambda_it}$ (es decir, que $\Phi(t)$ sea una matriz fundamental). - Caso 2: que $\psi_1,\psi_2$ sean soluciones y que $\Psi$ sea una matriz fundamental se sigue de la pizarra 34 y del [[Teorema de la forma general de una matriz fundamental\|teorema 4.2.5]], pero las diapositivas no hacen esa referencia. - Caso 3: la afirmación «rango $=nk-k$» se da sin demostración. |
| [[Método de Euler]] | Los puntos 2–5 de la diapositiva se dan sin demostración | En la diapositiva 16 los enunciados se enumeran sin deducción; las diapositivas no relacionan explícitamente «punto — lema». El punto 5 (raíces complejas múltiples) no se analiza por separado. |
| [[Integral general]] | La demostración del teorema 1.2.5 no se da en las diapositivas | La diapositiva 24 es la última de la lección 2; no hay demostración. |
| [[Teorema de Peano]] | Lo que las diapositivas no demuestran | - La solución se construye solo en $[t_0,t_0+h]$ («Demostremos que la solución de la ecuación integral existe en $[t_0,t_0+h]$», [[Lec05.pdf#page=6\|L5, diap. 6]]); las diapositivas no tratan el segmento $[t_0-h,t_0]$ ni el paso a un intervalo que contenga $t_0$. - Por qué cada uno de los tres términos tiende a cero solo se indica en la pizarra con flechas «$\to0$». |
| [[Teorema de Picard]] | Lo que las diapositivas no demuestran | La solución se construye solo en $[t_0,t_0+h]$ («Más exactamente, trabajaremos con $[t_0,t_0+h]$», [[Lec08.pdf#page=6\|L8, diap. 6]]); el segmento $[t_0-h,t_0]$ no se trata. |
| [[Teorema de unicidad para EDO de primer orden]] | La demostración no se da en la lección 1 | El teorema 1.1.2 se da solo como enunciado. En las diapositivas la unicidad se demuestra únicamente para sistemas normales en el capítulo 2 — véase [[Teorema de unicidad]]; las diapositivas no deducen explícitamente el teorema 1.1.2 a partir de ese resultado. |
| [[Teorema de la linealidad del operador L]] | Las diapositivas no dan la demostración del teorema 3.2.1 | La anotación manuscrita solo explica qué significa «operador lineal». |
| [[Teorema de la solución completa y un compacto]] | La demostración del teorema 2.6.3 no aparece en las diapositivas | La diapositiva 7 es la última del archivo [[Lec11a-es]]; no hay demostración ni en las diapositivas impresas ni en las pizarras. |
| [[Teorema de existencia de una solución completa]] | Lo que las diapositivas no justifican | El paso «prolonguemos esta solución a la derecha y a la izquierda mientras sea posible» se da sin demostrar que este proceso conduce a una solución en un intervalo maximal. Las condiciones sobre $f$ (probablemente las mismas que en el §6: $f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$, [[Lec10.pdf#page=9\|L10, diap. 9]]) no se repiten en el enunciado del teorema 2.6.2. |
| [[Teorema de existencia y unicidad para EDL-n]] | La existencia precisamente en $(a,b)$ no se demuestra en las diapositivas | El punto 1 del teorema afirma la existencia de solución en todo $(a,b)$, mientras que la demostración remite al teorema de Picard, que da una solución solo en el intervalo $[t_0-h,t_0+h]$ ([[Lec08.pdf#page=6\|L8, diap. 6]]). El paso a todo el intervalo $(a,b)$ no se justifica en las diapositivas. |
| [[Teorema de existencia y unicidad para sistemas lineales]] | Las diapositivas no dan la demostración del teorema 4.1.1 ni de su corolario | Solo se dan los enunciados. |
| [[Teorema de existencia y unicidad]] | Las diapositivas no dan la demostración del teorema 2.5.2 | Solo se da el enunciado. |
| [[Fórmula de Ostrogradski–Liouville]] | División entre $W$ | El paso $\dfrac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt$ supone $W\neq0$; el caso $W\equiv0$ solo se menciona por separado en la observación. ([[Lec16.pdf#page=10\|L16, diap. 10]]) |
| [[Polinomio característico]] | No hay una demostración aparte del lema 3.3.1 | Sobre el lema la diapositiva solo escribe la identidad $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$. |

Total de lagunas de la etapa 2: **20**.

## Lagunas en las preguntas de examen (etapa 3)

En las respuestas de `Preguntas/` estos puntos se marcan con el callout `[!gap]` directamente en la sección «Respuesta detallada»; las demostraciones que faltan no se inventaron. La confianza de una respuesta (`confidence` en las propiedades) se rebaja cuando la laguna afecta al núcleo de la pregunta.

| Pregunta | Laguna | Qué falta exactamente |
|---|---|---|
| [[Q07 Integral e integral suave\|Q07]] | La demostración del teorema 1.2.5 no aparece en las diapositivas | Solo se da el enunciado ([[Lec02.pdf#page=24\|L2, diap. 24]]). |
| [[Q12 Ecuación lineal de primer orden\|Q12]] | La fórmula del problema de Cauchy sin deducción | En las pizarras solo se deduce la fórmula de la solución general; la del problema de Cauchy se da sin deducción ([[Lec04.pdf#page=4\|L4, diap. 4]]). |
| [[Q14 Inicio de la demostración del teorema de Peano\|Q14]] | Solo el segmento $[t_0,t_0+h]$ | La solución se construye en $[t_0,t_0+h]$ («Demostremos que la solución de la ecuación integral existe en $[t_0,t_0+h]$»); las diapositivas no tratan el segmento $[t_0-h,t_0]$ ([[Lec05.pdf#page=6\|L5, diap. 6]]). |
| [[Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli\|Q17]] | Demostración del lema de Arzelà–Ascoli | Las diapositivas dan el lema sin demostración ([[Lec05.pdf#page=14\|L5, diap. 14]]). |
| [[Q19 Conclusión de la demostración del teorema de Peano\|Q19]] | Justificación de los tres límites | En la pizarra, que cada uno de los tres términos tiende a cero solo se indica con flechas «→0» ([[Lec05.pdf#page=18\|L5, diap. 18]]). |
| [[Q19 Conclusión de la demostración del teorema de Peano\|Q19]] | El segmento $[t_0-h,t_0]$ | La existencia se demuestra en $[t_0,t_0+h]$; la otra mitad y el paso a un intervalo que contenga $t_0$ no se tratan ([[Lec05.pdf#page=6\|L5, diap. 6]]). |
| [[Q20 Sistemas normales y su relación con las EDO de orden m\|Q20]] | La implicación recíproca en la proposición 2.1.1 | En la pizarra pone «⇔», pero solo se desarrolla que una solución de la ecuación da una solución del sistema ([[Lec06.pdf#page=8\|L6, diap. 8]]). |
| [[Q26 Teorema de Picard e inicio de su demostración\|Q26]] | Demostración del lema 2.4.1 | Para sistemas el lema se da sin demostración (para una ecuación escalar es el lema 1.4.1) ([[Lec08.pdf#page=5\|L8, diap. 5]]). |
| [[Q26 Teorema de Picard e inicio de su demostración\|Q26]] | El segmento $[t_0-h,t_0]$ | «Más exactamente, trabajaremos con $[t_0,t_0+h]$»: la segunda mitad del intervalo no se trata ([[Lec08.pdf#page=6\|L8, diap. 6]]). |
| [[Q30 Conclusión de la demostración del teorema de Picard\|Q30]] | El segmento $[t_0-h,t_0]$ | La solución se construye en $[t_0,t_0+h]$ ([[Lec08.pdf#page=6\|L8, diap. 6]]). |
| [[Q32 Lema de Gronwall\|Q32]] | El caso $t\le t_0$ | En la pizarra: «El caso $t\le t_0$ se trata de manera análoga» ([[Lec09.pdf#page=14\|L9, diap. 14]]). |
| [[Q33 Teorema de unicidad\|Q33]] | Las gráficas de las soluciones en el entorno $U$ | En la pizarra se supone que $(t,\varphi_i(t))\in U(t_0,x_0)$ en todo $(a_i,b_i)$; no se discute cómo reducir los intervalos si fuera necesario ([[Lec10.pdf#page=5\|L10, diap. 5]]). |
| [[Q34 Teorema de existencia y unicidad\|Q34]] | Demostración del teorema 2.5.2 | La diapositiva solo da el enunciado ([[Lec10.pdf#page=8\|L10, diap. 8]]). |
| [[Q36 Condiciones para prolongar una solución más allá de un punto\|Q36]] | El intervalo de $\varphi_1$ en el pegado | En la pizarra el intervalo de la solución $\varphi_1$ y el dominio de continuidad de $f$ están escritos de forma imprecisa ⟦A-L10P12⟧; el paso al límite cuando $t\to b$ se da sin explicación ([[Lec10.pdf#page=12\|L10, diap. 12]], [[Lec10.pdf#page=13\|diap. 13]]). |
| [[Q37 Teorema de existencia de una solución completa\|Q37]] | El proceso de prolongación | El paso «prolonguemos esta solución a la derecha y a la izquierda mientras sea posible» no se justifica; las condiciones sobre $f$ no se repiten en el enunciado ([[Lec11a.pdf#page=5\|L11a, diap. 5]]). |
| [[Q38 Teorema de la solución completa y un compacto\|Q38]] | Demostración del teorema 2.6.3 | Las diapositivas no contienen la demostración ([[Lec11a.pdf#page=7\|L11a, diap. 7]]). |
| [[Q40 Teorema de existencia y unicidad para EDL-n\|Q40]] | Existencia en todo $(a,b)$ | La demostración remite al teorema de Picard, que da una solución solo en $[t_0-h,t_0+h]$; el paso a todo $(a,b)$ no se justifica en las diapositivas ([[Lec11b.pdf#page=11\|L11b, diap. 11]], [[Lec08.pdf#page=6\|L8, diap. 6]]). |
| [[Q41 Propiedades del operador L\|Q41]] | Demostración del teorema 3.2.1 | La anotación manuscrita solo explica qué significa «operador lineal»; no hay demostración ([[Lec12.pdf#page=5\|L12, diap. 5]]). |
| [[Q46 Polinomio característico y sus raíces\|Q46]] | Demostración del lema 3.3.1 | Sobre el lema solo se escribe la identidad $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$ ([[Lec13.pdf#page=8\|L13, diap. 8]]). |
| [[Q47 Cuasimonomios y su independencia lineal\|Q47]] | Demostración del lema 3.3.3 | Solo se da la idea: inducción sobre el número $S$ de $\lambda$ distintos del conjunto ([[Lec13.pdf#page=11\|L13, diap. 11]]). |
| [[Q49 Justificación del método de Euler\|Q49]] | Puntos 2–5 sin demostración | En la diapositiva «Justificación del método de Euler» los enunciados se enumeran sin deducción; no se indica la correspondencia «punto — lema», y el punto 5 (raíces complejas múltiples) no se analiza por separado ([[Lec13.pdf#page=16\|L13, diap. 16]]). |
| [[Q51 Justificación del método de Lagrange\|Q51]] | Resolubilidad del sistema para $\alpha_i'$ | Las diapositivas no explican por qué el sistema del teorema 3.4.2 tiene solución ([[Lec14.pdf#page=7\|L14, diap. 7]]). |
| [[Q52 Existencia y unicidad de soluciones de un sistema lineal\|Q52]] | Demostración del teorema 4.1.1 | La diapositiva solo da los enunciados del teorema y del corolario ([[Lec15.pdf#page=7\|L15, diap. 7]]). |
| [[Q61 Justificación del método de Euler para sistemas lineales\|Q61]] | Casos 1 y 3 sin demostración | La independencia lineal de $\gamma_ie^{\lambda_it}$ (caso 1) y la afirmación sobre el rango $nk-k$ (caso 3) no se demuestran en las diapositivas ([[Lec15.pdf#page=31\|L15, diap. 31]], [[Lec15.pdf#page=35\|diap. 35]]). |
| [[Q62 Lema de la derivada de un determinante\|Q62]] | El último paso | La pizarra no dice explícitamente que los grupos de términos son los desarrollos de determinantes con una fila derivada ([[Lec16.pdf#page=7\|L16, diap. 7]]). |
| [[Q63 Fórmula de Ostrogradski–Liouville\|Q63]] | División entre $W$ | El paso $\frac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt$ supone $W\neq0$; el caso $W\equiv0$ solo se menciona en la observación ([[Lec16.pdf#page=10\|L16, diap. 10]], [[Lec16.pdf#page=11\|diap. 11]]). |

Total: **26** lagunas en **24** preguntas.

### Confianza de las respuestas

| `confidence` | Preguntas |
|---|---|
| `high` (43) | [[Q01 EDO de primer orden, solución, curva integral, problema de Cauchy\|Q01]], [[Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares\|Q02]], [[Q03 Campo de direcciones\|Q03]], [[Q04 Elementos del campo de direcciones y curvas integrales, método de las isoclinas\|Q04]], [[Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular\|Q05]], [[Q06 Existencia y unicidad para ecuaciones en forma simétrica\|Q06]], [[Q07 Integral e integral suave\|Q07]], [[Q08 Ecuaciones con variables separadas\|Q08]], [[Q09 Ecuaciones de variables separables\|Q09]], [[Q10 Ecuaciones exactas\|Q10]], [[Q11 Factor integrante\|Q11]], [[Q12 Ecuación lineal de primer orden\|Q12]], [[Q13 Teorema de Peano y lema de la ecuación integral equivalente\|Q13]], [[Q15 Poligonales de Euler y el lema de sus propiedades\|Q15]], [[Q16 Lema de la desigualdad para poligonales de Euler\|Q16]], [[Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler\|Q18]], [[Q20 Sistemas normales y su relación con las EDO de orden m\|Q20]], [[Q21 Interpretación mecánica de un sistema normal\|Q21]], [[Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales\|Q22]], [[Q23 Condición de Lipschitz y condición de Lipschitz local\|Q23]], [[Q24 Criterio de lipschitzianidad local\|Q24]], [[Q25 Teorema de las funciones lipschitzianas en compactos\|Q25]], [[Q27 Lema de las propiedades de las iteraciones de Picard\|Q27]], [[Q28 Lema de la estimación de las iteraciones de Picard\|Q28]], [[Q29 Lema de la convergencia uniforme de las iteraciones de Picard\|Q29]], [[Q31 Punto de unicidad y dominio de unicidad\|Q31]], [[Q32 Lema de Gronwall\|Q32]], [[Q35 Prolongación de soluciones\|Q35]], [[Q39 EDO lineales de orden superior, definiciones básicas\|Q39]], [[Q42 Wronskiano\|Q42]], [[Q43 Teorema de las propiedades del wronskiano\|Q43]], [[Q44 Sistema fundamental de soluciones y el teorema de su existencia\|Q44]], [[Q45 Teorema de la solución general de una EDLH-n\|Q45]], [[Q48 Sistema fundamental real\|Q48]], [[Q50 Solución general de una EDLNH-n\|Q50]], [[Q51 Justificación del método de Lagrange\|Q51]], [[Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo\|Q53]], [[Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo\|Q54]], [[Q55 Existencia de una matriz fundamental\|Q55]], [[Q56 Solución general de un sistema lineal homogéneo\|Q56]], [[Q57 Forma general de una matriz fundamental\|Q57]], [[Q59 Solución general de un sistema lineal no homogéneo\|Q59]], [[Q60 Justificación del método de Lagrange para sistemas lineales\|Q60]] |
| `medium` (14) | [[Q14 Inicio de la demostración del teorema de Peano\|Q14]], [[Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli\|Q17]], [[Q19 Conclusión de la demostración del teorema de Peano\|Q19]], [[Q26 Teorema de Picard e inicio de su demostración\|Q26]], [[Q30 Conclusión de la demostración del teorema de Picard\|Q30]], [[Q33 Teorema de unicidad\|Q33]], [[Q36 Condiciones para prolongar una solución más allá de un punto\|Q36]], [[Q37 Teorema de existencia de una solución completa\|Q37]], [[Q40 Teorema de existencia y unicidad para EDL-n\|Q40]], [[Q41 Propiedades del operador L\|Q41]], [[Q46 Polinomio característico y sus raíces\|Q46]], [[Q58 Teorema de las propiedades de la matriz fundamental\|Q58]], [[Q62 Lema de la derivada de un determinante\|Q62]], [[Q63 Fórmula de Ostrogradski–Liouville\|Q63]] |
| `low` (6) | [[Q34 Teorema de existencia y unicidad\|Q34]], [[Q38 Teorema de la solución completa y un compacto\|Q38]], [[Q47 Cuasimonomios y su independencia lineal\|Q47]], [[Q49 Justificación del método de Euler\|Q49]], [[Q52 Existencia y unicidad de soluciones de un sistema lineal\|Q52]], [[Q61 Justificación del método de Euler para sistemas lineales\|Q61]] |
