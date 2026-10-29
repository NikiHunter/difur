---
type: lagunas
status: abierto
---
# Lagunas en la base de demostraciones

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Examen/Lagunas.md`](../../../diffeq/es/Examen/Lagunas.md). Edite la fuente, no este archivo.

Aquí se registra lo que **no está en las fuentes procesadas**. Está prohibido presentar material ausente como contenido de las clases.

> [!IMPORTANT]
> **Falta la lista de preguntas de examen**
>
> La lista oficial de preguntas está en el archivo `Вопросы к экзамену.docx` **en la segunda parte del archivo comprimido**. Por indicación del usuario, el segundo archivo y este fichero no se leyeron en esta pasada. No se ha formulado ni respondido ninguna pregunta. Véase [Registro de incidencias](<../Registro de incidencias.md>).

> [!IMPORTANT]
> **Las lecciones 10–16 no están procesadas**
>
> Los ocho PDF de la segunda parte (`ode25_26_lecture_10_notes.pdf` … `ode25_26_lecture_16_notes.pdf`, la lección 11 en dos archivos) figuran en [MANIFEST](<../Fuentes/Manifiesto de fuentes.md>), pero no se extrajeron ni se leyeron. Por ahora no se admite ninguna afirmación sobre su contenido.

> [!IMPORTANT]
> **Las respuestas escritas del examen no están redactadas**
>
> La etapa 3 (las notas de `Preguntas/` con bloques `![[…#^…]]` incrustados) no ha empezado: no hay lista de preguntas ni etapa 2 (las notas atómicas de `Conceptos/` y `Ejemplos/`). El formato del examen es **escrito** (confirmado por el usuario).

> [!IMPORTANT]
> **⟦G-L06P04⟧ Una página sin texto**
>
> La página 4 del archivo `Lec06.pdf` no contiene texto extraíble. Su contenido solo está disponible en el PDF incrustado; la transcripción está vacía. Véase [Lec06, diapositiva 4](../Fuentes/Texto/Lec06-es.md#s4).

> [!WARNING]
> **Datos estándar ajenos al curso**
>
> Si para preparar las respuestas hace falta un dato que no está en ninguna diapositiva, debe marcarse como `> [!external]` (con la indicación `needs-check`) y no atribuirse a las clases. En la parte actual no hay inserciones de este tipo.

---

# Actualización tras la importación de la parte 2 y la etapa 2

> [!NOTE]
> **Estado de los puntos anteriores**
>
> Los puntos «Falta la lista de preguntas de examen», «Las lecciones 10–16 no están procesadas» y «Las respuestas escritas no están redactadas» describen el estado tras la parte 1 y están **cerrados**: las preguntas se han leído (63 puntos, véase [MANIFEST](<../Fuentes/Manifiesto de fuentes.md>)), las lecciones 10–16 están transcritas y la etapa 2 está hecha. El punto `⟦G-L06P04⟧` está cerrado: la página es la portada del capítulo 2 (véase [Registro de incidencias](<../Registro de incidencias.md>)).

## Lagunas en la base de demostraciones de las diapositivas (etapa 2)

A continuación figuran los puntos donde las diapositivas **no tienen demostración o les falta un paso del razonamiento**. En las notas se marcan con el callout `[!gap]`; en las respuestas a las preguntas no se inventa lo que falta. La lista se genera automáticamente a partir de las notas de `Conceptos/` y `Ejemplos/`.

| Nota | Laguna | Detalles |
|---|---|---|
| [Lema de Arzelà–Ascoli](<../Conceptos/Lema de Arzelà–Ascoli.md>) | La demostración del lema de Arzelà–Ascoli no se da en las diapositivas | El lema se usa como un hecho dado en la demostración del [teorema de Peano](<../Conceptos/Teorema de Peano.md>). |
| [Lema de la derivada de un determinante](<../Conceptos/Lema de la derivada de un determinante.md>) | El último paso no se desarrolla | La pizarra no dice explícitamente que el $`k`$-ésimo grupo de términos del paréntesis es el desarrollo del determinante con la fila $`k`$-ésima derivada. |
| [Lema de la independencia lineal de los cuasimonomios](<../Conceptos/Lema de la independencia lineal de los cuasimonomios.md>) | La demostración del lema 3.3.3 no se da en las diapositivas | Solo se da la idea (inducción sobre el número de $`\lambda`$ distintos); no se desarrollan ni la base ni el paso de inducción. |
| [Lema de las ecuaciones integrales equivalentes para sistemas](<../Conceptos/Lema de las ecuaciones integrales equivalentes para sistemas.md>) | La demostración del lema 2.4.1 no se da en las diapositivas | Para una ecuación escalar el mismo enunciado se demuestra en el [lema 1.4.1](<../Conceptos/Lema de la ecuación integral equivalente.md>); para sistemas las diapositivas no tienen una demostración aparte. |
| [Ecuación lineal de primer orden](<../Conceptos/Ecuación lineal de primer orden.md>) | La fórmula de la solución del problema de Cauchy no se deduce en las diapositivas | En las pizarras solo se deduce la fórmula de la solución general; la del problema de Cauchy se da sin deducción. |
| [Método de Lagrange](<../Conceptos/Método de Lagrange.md>) | La resolubilidad del sistema para $`\alpha_i'`$ no se discute en las diapositivas | Las diapositivas no explican por qué el sistema del teorema 3.4.2 tiene solución. |
| [Método de Euler para sistemas lineales](<../Conceptos/Método de Euler para sistemas lineales.md>) | Qué no se demuestra en el método de Euler para sistemas | - Caso 1: no se demuestra la independencia lineal de las columnas $`\gamma_ie^{\lambda_it}`$ (es decir, que $`\Phi(t)`$ sea una matriz fundamental). - Caso 2: que $`\psi_1,\psi_2`$ sean soluciones y que $`\Psi`$ sea una matriz fundamental se sigue de la pizarra 34 y del [teorema 4.2.5](<../Conceptos/Teorema de la forma general de una matriz fundamental.md>), pero las diapositivas no hacen esa referencia. - Caso 3: la afirmación «rango $`=nk-k`$» se da sin demostración. |
| [Método de Euler](<../Conceptos/Método de Euler.md>) | Los puntos 2–5 de la diapositiva se dan sin demostración | En la diapositiva 16 los enunciados se enumeran sin deducción; las diapositivas no relacionan explícitamente «punto — lema». El punto 5 (raíces complejas múltiples) no se analiza por separado. |
| [Integral general](<../Conceptos/Integral general.md>) | La demostración del teorema 1.2.5 no se da en las diapositivas | La diapositiva 24 es la última de la lección 2; no hay demostración. |
| [Teorema de Peano](<../Conceptos/Teorema de Peano.md>) | Lo que las diapositivas no demuestran | - La solución se construye solo en $`[t_0,t_0+h]`$ («Demostremos que la solución de la ecuación integral existe en $`[t_0,t_0+h]`$», [L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6)); las diapositivas no tratan el segmento $`[t_0-h,t_0]`$ ni el paso a un intervalo que contenga $`t_0`$. - Por qué cada uno de los tres términos tiende a cero solo se indica en la pizarra con flechas «$`\to0`$». |
| [Teorema de Picard](<../Conceptos/Teorema de Picard.md>) | Lo que las diapositivas no demuestran | La solución se construye solo en $`[t_0,t_0+h]`$ («Más exactamente, trabajaremos con $`[t_0,t_0+h]`$», [L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)); el segmento $`[t_0-h,t_0]`$ no se trata. |
| [Teorema de unicidad para EDO de primer orden](<../Conceptos/Teorema de unicidad para EDO de primer orden.md>) | La demostración no se da en la lección 1 | El teorema 1.1.2 se da solo como enunciado. En las diapositivas la unicidad se demuestra únicamente para sistemas normales en el capítulo 2 — véase [Teorema de unicidad](<../Conceptos/Teorema de unicidad.md>); las diapositivas no deducen explícitamente el teorema 1.1.2 a partir de ese resultado. |
| [Teorema de la linealidad del operador L](<../Conceptos/Teorema de la linealidad del operador L.md>) | Las diapositivas no dan la demostración del teorema 3.2.1 | La anotación manuscrita solo explica qué significa «operador lineal». |
| [Teorema de la solución completa y un compacto](<../Conceptos/Teorema de la solución completa y un compacto.md>) | La demostración del teorema 2.6.3 no aparece en las diapositivas | La diapositiva 7 es la última del archivo [Lec11a-es](../Fuentes/Texto/Lec11a-es.md); no hay demostración ni en las diapositivas impresas ni en las pizarras. |
| [Teorema de existencia de una solución completa](<../Conceptos/Teorema de existencia de una solución completa.md>) | Lo que las diapositivas no justifican | El paso «prolonguemos esta solución a la derecha y a la izquierda mientras sea posible» se da sin demostrar que este proceso conduce a una solución en un intervalo maximal. Las condiciones sobre $`f`$ (probablemente las mismas que en el §6: $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,loc}(G)`$, [L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9)) no se repiten en el enunciado del teorema 2.6.2. |
| [Teorema de existencia y unicidad para EDL-n](<../Conceptos/Teorema de existencia y unicidad para EDL-n.md>) | La existencia precisamente en $`(a,b)`$ no se demuestra en las diapositivas | El punto 1 del teorema afirma la existencia de solución en todo $`(a,b)`$, mientras que la demostración remite al teorema de Picard, que da una solución solo en el intervalo $`[t_0-h,t_0+h]`$ ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)). El paso a todo el intervalo $`(a,b)`$ no se justifica en las diapositivas. |
| [Teorema de existencia y unicidad para sistemas lineales](<../Conceptos/Teorema de existencia y unicidad para sistemas lineales.md>) | Las diapositivas no dan la demostración del teorema 4.1.1 ni de su corolario | Solo se dan los enunciados. |
| [Teorema de existencia y unicidad](<../Conceptos/Teorema de existencia y unicidad.md>) | Las diapositivas no dan la demostración del teorema 2.5.2 | Solo se da el enunciado. |
| [Fórmula de Ostrogradski–Liouville](<../Conceptos/Fórmula de Ostrogradski–Liouville.md>) | División entre $`W`$ | El paso $`\dfrac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt`$ supone $`W\neq0`$; el caso $`W\equiv0`$ solo se menciona por separado en la observación. ([L16, diap. 10](../Fuentes/Texto/Lec16-es.md#s10)) |
| [Polinomio característico](<../Conceptos/Polinomio característico.md>) | No hay una demostración aparte del lema 3.3.1 | Sobre el lema la diapositiva solo escribe la identidad $`L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)`$. |

Total de lagunas de la etapa 2: **20**.

## Lagunas en las preguntas de examen (etapa 3)

En las respuestas de `Preguntas/` estos puntos se marcan con el callout `[!gap]` directamente en la sección «Respuesta detallada»; las demostraciones que faltan no se inventaron. La confianza de una respuesta (`confidence` en las propiedades) se rebaja cuando la laguna afecta al núcleo de la pregunta.

| Pregunta | Laguna | Qué falta exactamente |
|---|---|---|
| [Q07](<../Preguntas/Q07 Integral e integral suave.md>) | La demostración del teorema 1.2.5 no aparece en las diapositivas | Solo se da el enunciado ([L2, diap. 24](../Fuentes/Texto/Lec02-es.md#s24)). |
| [Q12](<../Preguntas/Q12 Ecuación lineal de primer orden.md>) | La fórmula del problema de Cauchy sin deducción | En las pizarras solo se deduce la fórmula de la solución general; la del problema de Cauchy se da sin deducción ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4)). |
| [Q14](<../Preguntas/Q14 Inicio de la demostración del teorema de Peano.md>) | Solo el segmento $`[t_0,t_0+h]`$ | La solución se construye en $`[t_0,t_0+h]`$ («Demostremos que la solución de la ecuación integral existe en $`[t_0,t_0+h]`$»); las diapositivas no tratan el segmento $`[t_0-h,t_0]`$ ([L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6)). |
| [Q17](<../Preguntas/Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli.md>) | Demostración del lema de Arzelà–Ascoli | Las diapositivas dan el lema sin demostración ([L5, diap. 14](../Fuentes/Texto/Lec05-es.md#s14)). |
| [Q19](<../Preguntas/Q19 Conclusión de la demostración del teorema de Peano.md>) | Justificación de los tres límites | En la pizarra, que cada uno de los tres términos tiende a cero solo se indica con flechas «→0» ([L5, diap. 18](../Fuentes/Texto/Lec05-es.md#s18)). |
| [Q19](<../Preguntas/Q19 Conclusión de la demostración del teorema de Peano.md>) | El segmento $`[t_0-h,t_0]`$ | La existencia se demuestra en $`[t_0,t_0+h]`$; la otra mitad y el paso a un intervalo que contenga $`t_0`$ no se tratan ([L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6)). |
| [Q20](<../Preguntas/Q20 Sistemas normales y su relación con las EDO de orden m.md>) | La implicación recíproca en la proposición 2.1.1 | En la pizarra pone «⇔», pero solo se desarrolla que una solución de la ecuación da una solución del sistema ([L6, diap. 8](../Fuentes/Texto/Lec06-es.md#s8)). |
| [Q26](<../Preguntas/Q26 Teorema de Picard e inicio de su demostración.md>) | Demostración del lema 2.4.1 | Para sistemas el lema se da sin demostración (para una ecuación escalar es el lema 1.4.1) ([L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5)). |
| [Q26](<../Preguntas/Q26 Teorema de Picard e inicio de su demostración.md>) | El segmento $`[t_0-h,t_0]`$ | «Más exactamente, trabajaremos con $`[t_0,t_0+h]`$»: la segunda mitad del intervalo no se trata ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)). |
| [Q30](<../Preguntas/Q30 Conclusión de la demostración del teorema de Picard.md>) | El segmento $`[t_0-h,t_0]`$ | La solución se construye en $`[t_0,t_0+h]`$ ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)). |
| [Q32](<../Preguntas/Q32 Lema de Gronwall.md>) | El caso $`t\le t_0`$ | En la pizarra: «El caso $`t\le t_0`$ se trata de manera análoga» ([L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14)). |
| [Q33](<../Preguntas/Q33 Teorema de unicidad.md>) | Las gráficas de las soluciones en el entorno $`U`$ | En la pizarra se supone que $`(t,\varphi_i(t))\in U(t_0,x_0)`$ en todo $`(a_i,b_i)`$; no se discute cómo reducir los intervalos si fuera necesario ([L10, diap. 5](../Fuentes/Texto/Lec10-es.md#s5)). |
| [Q34](<../Preguntas/Q34 Teorema de existencia y unicidad.md>) | Demostración del teorema 2.5.2 | La diapositiva solo da el enunciado ([L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8)). |
| [Q36](<../Preguntas/Q36 Condiciones para prolongar una solución más allá de un punto.md>) | El intervalo de $`\varphi_1`$ en el pegado | En la pizarra el intervalo de la solución $`\varphi_1`$ y el dominio de continuidad de $`f`$ están escritos de forma imprecisa ⟦A-L10P12⟧; el paso al límite cuando $`t\to b`$ se da sin explicación ([L10, diap. 12](../Fuentes/Texto/Lec10-es.md#s12), [diap. 13](../Fuentes/Texto/Lec10-es.md#s13)). |
| [Q37](<../Preguntas/Q37 Teorema de existencia de una solución completa.md>) | El proceso de prolongación | El paso «prolonguemos esta solución a la derecha y a la izquierda mientras sea posible» no se justifica; las condiciones sobre $`f`$ no se repiten en el enunciado ([L11a, diap. 5](../Fuentes/Texto/Lec11a-es.md#s5)). |
| [Q38](<../Preguntas/Q38 Teorema de la solución completa y un compacto.md>) | Demostración del teorema 2.6.3 | Las diapositivas no contienen la demostración ([L11a, diap. 7](../Fuentes/Texto/Lec11a-es.md#s7)). |
| [Q40](<../Preguntas/Q40 Teorema de existencia y unicidad para EDL-n.md>) | Existencia en todo $`(a,b)`$ | La demostración remite al teorema de Picard, que da una solución solo en $`[t_0-h,t_0+h]`$; el paso a todo $`(a,b)`$ no se justifica en las diapositivas ([L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11), [L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)). |
| [Q41](<../Preguntas/Q41 Propiedades del operador L.md>) | Demostración del teorema 3.2.1 | La anotación manuscrita solo explica qué significa «operador lineal»; no hay demostración ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5)). |
| [Q46](<../Preguntas/Q46 Polinomio característico y sus raíces.md>) | Demostración del lema 3.3.1 | Sobre el lema solo se escribe la identidad $`L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)`$ ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8)). |
| [Q47](<../Preguntas/Q47 Cuasimonomios y su independencia lineal.md>) | Demostración del lema 3.3.3 | Solo se da la idea: inducción sobre el número $`S`$ de $`\lambda`$ distintos del conjunto ([L13, diap. 11](../Fuentes/Texto/Lec13-es.md#s11)). |
| [Q49](<../Preguntas/Q49 Justificación del método de Euler.md>) | Puntos 2–5 sin demostración | En la diapositiva «Justificación del método de Euler» los enunciados se enumeran sin deducción; no se indica la correspondencia «punto — lema», y el punto 5 (raíces complejas múltiples) no se analiza por separado ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16)). |
| [Q51](<../Preguntas/Q51 Justificación del método de Lagrange.md>) | Resolubilidad del sistema para $`\alpha_i'`$ | Las diapositivas no explican por qué el sistema del teorema 3.4.2 tiene solución ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7)). |
| [Q52](<../Preguntas/Q52 Existencia y unicidad de soluciones de un sistema lineal.md>) | Demostración del teorema 4.1.1 | La diapositiva solo da los enunciados del teorema y del corolario ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7)). |
| [Q61](<../Preguntas/Q61 Justificación del método de Euler para sistemas lineales.md>) | Casos 1 y 3 sin demostración | La independencia lineal de $`\gamma_ie^{\lambda_it}`$ (caso 1) y la afirmación sobre el rango $`nk-k`$ (caso 3) no se demuestran en las diapositivas ([L15, diap. 31](../Fuentes/Texto/Lec15-es.md#s31), [diap. 35](../Fuentes/Texto/Lec15-es.md#s35)). |
| [Q62](<../Preguntas/Q62 Lema de la derivada de un determinante.md>) | El último paso | La pizarra no dice explícitamente que los grupos de términos son los desarrollos de determinantes con una fila derivada ([L16, diap. 7](../Fuentes/Texto/Lec16-es.md#s7)). |
| [Q63](<../Preguntas/Q63 Fórmula de Ostrogradski–Liouville.md>) | División entre $`W`$ | El paso $`\frac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt`$ supone $`W\neq0`$; el caso $`W\equiv0`$ solo se menciona en la observación ([L16, diap. 10](../Fuentes/Texto/Lec16-es.md#s10), [diap. 11](../Fuentes/Texto/Lec16-es.md#s11)). |

Total: **26** lagunas en **24** preguntas.

### Confianza de las respuestas

| `confidence` | Preguntas |
|---|---|
| `high` (43) | [Q01](<../Preguntas/Q01 EDO de primer orden, solución, curva integral, problema de Cauchy.md>), [Q02](<../Preguntas/Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares.md>), [Q03](<../Preguntas/Q03 Campo de direcciones.md>), [Q04](<../Preguntas/Q04 Elementos del campo de direcciones y curvas integrales, método de las isoclinas.md>), [Q05](<../Preguntas/Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular.md>), [Q06](<../Preguntas/Q06 Existencia y unicidad para ecuaciones en forma simétrica.md>), [Q07](<../Preguntas/Q07 Integral e integral suave.md>), [Q08](<../Preguntas/Q08 Ecuaciones con variables separadas.md>), [Q09](<../Preguntas/Q09 Ecuaciones de variables separables.md>), [Q10](<../Preguntas/Q10 Ecuaciones exactas.md>), [Q11](<../Preguntas/Q11 Factor integrante.md>), [Q12](<../Preguntas/Q12 Ecuación lineal de primer orden.md>), [Q13](<../Preguntas/Q13 Teorema de Peano y lema de la ecuación integral equivalente.md>), [Q15](<../Preguntas/Q15 Poligonales de Euler y el lema de sus propiedades.md>), [Q16](<../Preguntas/Q16 Lema de la desigualdad para poligonales de Euler.md>), [Q18](<../Preguntas/Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler.md>), [Q20](<../Preguntas/Q20 Sistemas normales y su relación con las EDO de orden m.md>), [Q21](<../Preguntas/Q21 Interpretación mecánica de un sistema normal.md>), [Q22](<../Preguntas/Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales.md>), [Q23](<../Preguntas/Q23 Condición de Lipschitz y condición de Lipschitz local.md>), [Q24](<../Preguntas/Q24 Criterio de lipschitzianidad local.md>), [Q25](<../Preguntas/Q25 Teorema de las funciones lipschitzianas en compactos.md>), [Q27](<../Preguntas/Q27 Lema de las propiedades de las iteraciones de Picard.md>), [Q28](<../Preguntas/Q28 Lema de la estimación de las iteraciones de Picard.md>), [Q29](<../Preguntas/Q29 Lema de la convergencia uniforme de las iteraciones de Picard.md>), [Q31](<../Preguntas/Q31 Punto de unicidad y dominio de unicidad.md>), [Q32](<../Preguntas/Q32 Lema de Gronwall.md>), [Q35](<../Preguntas/Q35 Prolongación de soluciones.md>), [Q39](<../Preguntas/Q39 EDO lineales de orden superior, definiciones básicas.md>), [Q42](<../Preguntas/Q42 Wronskiano.md>), [Q43](<../Preguntas/Q43 Teorema de las propiedades del wronskiano.md>), [Q44](<../Preguntas/Q44 Sistema fundamental de soluciones y el teorema de su existencia.md>), [Q45](<../Preguntas/Q45 Teorema de la solución general de una EDLH-n.md>), [Q48](<../Preguntas/Q48 Sistema fundamental real.md>), [Q50](<../Preguntas/Q50 Solución general de una EDLNH-n.md>), [Q51](<../Preguntas/Q51 Justificación del método de Lagrange.md>), [Q53](<../Preguntas/Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo.md>), [Q54](<../Preguntas/Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md>), [Q55](<../Preguntas/Q55 Existencia de una matriz fundamental.md>), [Q56](<../Preguntas/Q56 Solución general de un sistema lineal homogéneo.md>), [Q57](<../Preguntas/Q57 Forma general de una matriz fundamental.md>), [Q59](<../Preguntas/Q59 Solución general de un sistema lineal no homogéneo.md>), [Q60](<../Preguntas/Q60 Justificación del método de Lagrange para sistemas lineales.md>) |
| `medium` (14) | [Q14](<../Preguntas/Q14 Inicio de la demostración del teorema de Peano.md>), [Q17](<../Preguntas/Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli.md>), [Q19](<../Preguntas/Q19 Conclusión de la demostración del teorema de Peano.md>), [Q26](<../Preguntas/Q26 Teorema de Picard e inicio de su demostración.md>), [Q30](<../Preguntas/Q30 Conclusión de la demostración del teorema de Picard.md>), [Q33](<../Preguntas/Q33 Teorema de unicidad.md>), [Q36](<../Preguntas/Q36 Condiciones para prolongar una solución más allá de un punto.md>), [Q37](<../Preguntas/Q37 Teorema de existencia de una solución completa.md>), [Q40](<../Preguntas/Q40 Teorema de existencia y unicidad para EDL-n.md>), [Q41](<../Preguntas/Q41 Propiedades del operador L.md>), [Q46](<../Preguntas/Q46 Polinomio característico y sus raíces.md>), [Q58](<../Preguntas/Q58 Teorema de las propiedades de la matriz fundamental.md>), [Q62](<../Preguntas/Q62 Lema de la derivada de un determinante.md>), [Q63](<../Preguntas/Q63 Fórmula de Ostrogradski–Liouville.md>) |
| `low` (6) | [Q34](<../Preguntas/Q34 Teorema de existencia y unicidad.md>), [Q38](<../Preguntas/Q38 Teorema de la solución completa y un compacto.md>), [Q47](<../Preguntas/Q47 Cuasimonomios y su independencia lineal.md>), [Q49](<../Preguntas/Q49 Justificación del método de Euler.md>), [Q52](<../Preguntas/Q52 Existencia y unicidad de soluciones de un sistema lineal.md>), [Q61](<../Preguntas/Q61 Justificación del método de Euler para sistemas lineales.md>) |
