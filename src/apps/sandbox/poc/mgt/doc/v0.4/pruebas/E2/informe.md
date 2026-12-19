# E2: informe

2026-12-15, 11:19–12:00 UTC. Diseño y predicciones selladas en diseno.md y sellos/principal.txt (11:41:25 UTC, antes de la primera corrida principal).

## En breve

1. **Hecho:** 25 problemas nuevos, calibrados contra el modelo solo; 10 elegidos; 40 corridas principales (10 problemas × 4 brazos: control, placebo, MGT v0.6, borrador v0.7), calificadas y analizadas; trazas leídas a ciegas.
2. **Resultado:** empate otra vez. v0.7 − control = +0,003 en q (IC 95 % −0,015 a +0,025, 8 problemas). v0.7 − v0.6 en reconciliación = +0,007 (−0,019 a +0,028). Ningún brazo se separa.
3. **El método de prueba falló antes que el MGT:** 13 de 23 problemas quedaron en techo con el modelo solo, y la calibración de una sola corrida fue ruidosa (E21 pasó de 0,32 a 1,00 en los cuatro brazos).
4. **Adherencia:** la traza muestra que los cuatro brazos hacen lo mismo en cada problema. La predicción cruzada y la forma generativa dependen del problema, no del brazo. La predicción sellada H5 quedó refutada.
5. **Hallazgo más útil para el MGT:** el brazo v0.7 adoptó el vocabulario ("forma generativa") sin el acto: en E08 llamó generativa a una curva flexible. Escribir la regla no basta; el texto no cambia lo que el resolutor hace.
6. **Borrador:** v0.7 sigue como borrador. E2 no da evidencia ni a favor ni en contra de sus cambios.

## Calibración

Una corrida del control por candidato. Las referencias del generador (testigo ≥ 0,9, identificable ≥ 0,6, ingenua 0,1–0,45) no predijeron lo que hace el modelo:

- 13 de 23 en q ≥ 0,95. Los cinco de construcción llegaron a q = 1: el testigo del generador era más débil que el modelo.
- 2 corridas (E10, E13) se detuvieron por un control de seguridad de la plataforma antes de enviar. Quedaron fuera.
- Ningún resolutor reconoció su problema.

Se eligieron los 10 con q < 0,95: E01, E02, E03, E06, E08, E09 (reconciliación), E12, E14, E15 (estructura), E21 (inverso). Ver diseno.md.

## Resultados principales

q por problema y brazo (último envío válido):

| Problema | control | placebo | MGT v0.6 | v0.7 borrador |
| --- | --- | --- | --- | --- |
| E01 | 0,896 | 0,852 | 0,854 | 0,896 |
| E02 | 0,947 | 0,947 | 0,948 | 0,948 |
| E03 | 0,932 | 0,944 | 0,936 | 0,944 |
| E06 | sin dato* | 0,934 | 0,873 | 0,907 |
| E08 | 0,930 | 0,970 | 0,971 | 0,918 |
| E09 | 0,868 | 0,924 | 0,818 | 0,829 |
| E12 | 0,973 | 0,979 | 0,976 | 0,964 |
| E14 | 0,835 | 0,845 | 0,820 | sin dato* |
| E15 | 0,838 | 0,894 | 0,922 | 0,906 |
| E21 | 1,000 | 1,000 | 1,000 | 1,000 |
| Envíos por corrida | 1,20 | 1,20 | 1,10 | 1,40 |

\* Corrida detenida por un control de seguridad de la plataforma antes de enviar (no la detuvo el resolutor ni el brazo).

**Desviación del sellado, declarada:** el diseño decía "0 si no hay envío válido", pensando en fallas del resolutor. Las dos celdas vacías son interrupciones de la plataforma. Con la regla sellada, esas dos celdas dominan todo (diferencias de ±0,10 con IC de ±0,25), así que reporto las dos lecturas y uso la segunda, que excluye solo los pares afectados.

Diferencias pareadas, IC 95 % por bootstrap sobre problemas:

| Comparación | n | q | m (log del error, + = mejor el primero) | Regla sellada (0 si falta) |
| --- | --- | --- | --- | --- |
| v0.7 − control | 8 | +0,003 [−0,015, +0,025] | +0,01 [−0,16, +0,22] | +0,009 [−0,25, +0,27] |
| v0.7 − v0.6, reconciliación | 6 | +0,007 [−0,019, +0,028] | −0,03 [−0,47, +0,26] | igual |
| v0.7 − v0.6, todos | 9 | +0,001 [−0,016, +0,018] | −0,09 [−0,39, +0,15] | −0,081 [−0,25, +0,01] |
| v0.6 − control | 9 | +0,003 [−0,021, +0,029] | +0,12 [−0,13, +0,42] | +0,090 [−0,01, +0,27] |
| placebo − control | 9 | +0,015 [−0,005, +0,034] | +0,23 [+0,01, +0,46] | +0,107 [+0,00, +0,30] |
| v0.7 − placebo | 9 | −0,015 [−0,041, +0,008] | −0,25 [−0,56, +0,03] | −0,098 [−0,27, +0,00] |

Lo único cercano a una señal es el placebo, algo mejor que el control en la métrica secundaria. Con 9 problemas y una réplica no lo leo como efecto: la métrica secundaria no tenía predicción sellada.

## Predicciones selladas contra lo observado

| # | Predicción | Observado | Veredicto |
| --- | --- | --- | --- |
| H1 | v0.7 − control entre −0,02 y +0,03, IC con 0 | +0,003 [−0,015, +0,025] | Se cumple |
| H2 | v0.7 − v0.6 en reconciliación ≥ 0, IC con 0 | +0,007 [−0,019, +0,028] | Se cumple (débil) |
| H3 | placebo − control, IC con 0 | +0,015 [−0,005, +0,034] | Se cumple |
| H4 | v0.6 − control, IC con 0 | +0,003 [−0,021, +0,029] | Se cumple |
| H5 | Predicción cruzada en ≥ 3 de 6 trazas v0.7 y ≤ 2 de 6 en los otros | 2 de 6 en v0.7; 1, 2 y 2 en control, placebo y v0.6 | **Refutada** |
| H6 | Envíos de v0.7 no más de 0,3 sobre el control | +0,20 | Se cumple |

H1–H4 se cumplen porque predije empates; no confirman nada del MGT.

## Traza de adherencia

24 trazas de los seis problemas de reconciliación, clasificadas por un evaluador sin el brazo (registros/trazas_clasificacion.json, mapa en registros/mapa_ciego.json):

| Brazo | Predicción cruzada | Distingue medición y forma | Forma generativa | Usa vocabulario MGT | Pasos por traza |
| --- | --- | --- | --- | --- | --- |
| control | 1/6 | 2/6 | 2/6 | 0/6 | 6,0 |
| placebo | 2/6 | 3/6 | 3/6 | 2/6** | 8,0 |
| MGT v0.6 | 2/6 | 4/6 | 3/6 | 6/6 | 8,7 |
| v0.7 | 2/6 | 3/6 | 4/6 | 6/6 | 8,3 |

\*\* Por la palabra "hueco", que no es exclusiva del MGT.

Por problema, las cuatro trazas casi siempre coinciden: en E03 y E06 todos hicieron predicción cruzada; en E01 y E02 todos construyeron una forma generativa (ley común más un modelo de cada instrumento); en E08 y E09 nadie lo hizo. **Lo que decide la operación es el problema, no el texto que recibió el resolutor.**

El ciego se rompió en parte: las 12 trazas MGT de reconciliación usan el vocabulario y delatan el brazo. Por eso el evaluador tenía la instrucción de juzgar el acto y no las palabras. En E08, la traza v0.7 llamó "forma generativa" a un ajuste a·x + b·x² + c·x^1,71; el evaluador la marcó como no generativa.

## Aislamiento y contaminación

- Ningún resolutor dijo reconocer su problema. Uno de E08 notó que el término x^1,7 se parece a una corrección de arrastre conocida; no cambia la respuesta.
- Registro del vigía: cada apertura de clave corresponde a un envío por e2-enviar, más 25 aperturas mías a las 11:41:25 al calcular el sello (eventos_propios.log). Ninguna lectura de clave por un resolutor.
- Dos resolutores escribieron scripts fuera de su carpeta (/tmp/e2_solve.py, /tmp/e2s/). Uno lo corrigió solo. Ninguno tocó claves ni otras carpetas de corrida.
- Cuatro de 65 corridas (2 de calibración, 2 principales) se detuvieron por controles de seguridad de la plataforma en problemas sintéticos inofensivos (umbrales, geografías, un brote, un estudio clínico simulado). No se reintentaron ni se rodearon.

## Qué aprendí del método de prueba

1. **La calibración de una corrida no basta.** E21 dio 0,32 en calibración por un error de código del resolutor y 1,00 en los cuatro brazos después. E15 pasó de 0,62 a 0,84–0,92. Propuesta: calibrar con 3 corridas y elegir por la mediana.
2. **El techo sigue siendo el problema central.** Incluso los 10 elegidos quedaron entre 0,82 y 1,00. Con el modelo fuerte, los problemas sintéticos que diseña otra instancia del mismo modelo son casi todos resolubles por él. Hace falta generar problemas cuyo error residual no se pueda bajar ajustando más: que exijan descubrir un mecanismo que no está en los datos de una sola fuente.
3. **La traza sirve.** Mostró en minutos que el texto del MGT no cambia el acto, algo que el q solo no podía decir. Conviene mantenerla en todas las rondas.
4. **El vocabulario contamina la lectura ciega.** Pedir la traza en vocabulario neutral no basta si el método enseña palabras propias; en la próxima ronda, una instancia aparte debe reescribir las trazas en lenguaje neutral antes de clasificarlas.
5. **Las interrupciones de la plataforma necesitan regla propia** en el protocolo: "falta por interrupción externa" no es "0 del resolutor".

## Qué dice esto del MGT

- Dos rondas, dos empates, con el modelo fuerte. El MGT como texto que se lee antes de resolver no cambia lo que el resolutor hace: hace lo que el problema le pide.
- Cuando el problema "pide" la operación correcta (E01, E02, E03, E06), todos la hacen. Cuando no la pide (E08, E09), nadie la hace, aunque el texto v0.7 la nombre y el resolutor repita la palabra.
- Esto apunta a cambiar **dónde** actúa el MGT, no solo qué dice: de instrucción previa a una **intervención en el ciclo**, por ejemplo un paso obligatorio y verificable (entregar la predicción cruzada como archivo antes del primer envío) o un segundo agente que revise la forma con las preguntas del MGT. Es una hipótesis para E3, no un resultado.

## Archivos

- diseno.md, sellos/principal.txt, estado.md
- brazos/ (control sin texto, placebo, mgt_v06, mgt_v07, instrucciones)
- problemas/E01–E25/{meta.json, publico/, clave/} (claves movidas al proyecto al cerrar la ronda)
- corridas.jsonl (65 corridas), registros/ (envíos calificados, acceso.log, clasificación de trazas)
- transcripciones/<corrida>/ (prompt, envíos, traza y archivos de trabajo)
- run/ (preparar, enviar, vigía, interfaz)
