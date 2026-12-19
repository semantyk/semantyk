# MGT: hallazgos de las pruebas

2026-12-15 · Dan

Todos los fallos conocidos de todas las pruebas, del MGT, del protocolo y de la documentación. El detalle de cada ronda está en su `informe.md` (por ejemplo `E1/informe.md`). Ninguno de los cambios hechos por un fallo del MGT se ha vuelto a probar con problemas nuevos, control y réplicas suficientes. Los fallos de protocolo invalidan parte de los resultados que parecían buenos.

**Columnas:** componente = dónde ubico la causa (forma inicial, transformación, transformador, medición, fin) · ¿re-probado? = si el cambio se midió después y con qué.

## Fallos del MGT

| Id | Prueba | Qué falló | Componente | Causa probable | Qué se cambió | ¿Re-probado? |
| --- | --- | --- | --- | --- | --- | --- |
| F01 | Serie 1, caso 04 (Vulcano), v0 | Eligió agregar una forma (un planeta), como en Neptuno; era la opción equivocada | Forma inicial (peso del supuesto) | Llevó la gravedad de Newton fuera del terreno donde estaba probada | v1: peso por terreno; forma agregada provisional | Solo en Serie 1, con desenlace conocido (paridad, caso 50). Débil |
| F02 | Serie 1, caso 05 (éter), v1 | A medias: agregó y luego desenfocó tarde | Transformación (orden de operaciones) | Sin regla para cuándo abandonar una forma provisional | v2: umbral para abandonar una forma provisional | Débil |
| F03 | Serie 1, caso 08 (no sóficos, a ciegas), v1 | Acertó la estructura, falló el contenido | Transformación (construir la pieza) | El MGT ubica pero no construye | Nació "acoplar" | No como resolver |
| F04 | Serie 1, caso 14 (Copérnico y Kepler), v2 | A medias: desenfoque incompleto (epiciclos) | Forma inicial | Quitó un supuesto y conservó otro del que dependían los epiciclos | Concepto "desenfoque a medias" (FI-02) | Débil |
| F05 | Serie 1, caso 27 (frenología), v2 | A medias: no descomponía la propuesta | Forma inicial | Juzgó la propuesta como un todo | v3: regla "descomponer" (FI-04) | Débil (casos 34, 37) |
| F06 | Serie 1, caso 29 (Aristarco), v2 | Falló: debía suspender | Medición (decisión) | Solo existían aceptar y rechazar; confundió predicción no medible con forma ad hoc | v3: suspender; ad hoc = no predice nada nuevo | Débil (casos 38, 45) |
| F07 | Serie 1, caso 31 (Big Bang), v2 | A medias: confundió medición con forma | Medición | Sin la idea de que la medición es un MGT | v3: ubicar la falla en su componente, incluida la medición (IS-06) | Débil (caso 35) |
| F08 | Serie 2 R1, v3 | Decisión sí/no 7/10 contra 9/10 del consenso; idea clave 1/10 | Forma inicial (consenso) | Desconfiar del consenso por defecto | v4: el consenso cuenta como evidencia (IS-04) | S2 R4 con v5: no se volvió a medir la decisión sí/no limpia (ver P03) |
| F09 | Serie 2 R2, v3 | Idea clave 0 limpias (1/7/2); 9/10 solo extendían la técnica conocida | Transformación | Sin paso para nombrar la barrera ni generar ideas fuera de la técnica conocida | v4: pasos Barrera y Generar (≥3 ideas) | S2 R3: no mejoró la idea clave (1/7/2) |
| F10 | Serie 2 R3, v4 | Veía la barrera (9/10) pero elegía ideas que no la rompían | Transformación | Ver el hueco no es construir la pieza | v5: cada candidato dice qué rompe; "método de siempre + pieza nueva" | S2 R4: 5/4/1 contra 2/5/3. Moderada, 10 problemas, sin réplicas |
| F11 | Serie 2 R4, v5 | Lema real acertado 2/10: reformulaba la meta o refinaba la herramienta vieja | Transformación (agregar una forma) | TR-01 sin criterio de objeto nuevo | v6: objeto nuevo, balance, juguete | "Encuentra el lema": 41 contra 40, empate |
| F12 | Encuentra el lema, v6 | Empate; ninguno de los dos brazos demostró el paso clave; la regla del juguete no se cumplió | Transformación | La regla se escribió pero el resolutor no la ejecutó; formato rígido | v7: el MGT como lente, no formulario | No como tal |
| F13 | Diagnóstico, v6 | 88/240 contra 112/240 (1 ganada, 16 perdidas, 3 empates) | Medición (protocolo, ver P07) y transformador | Condiciones desiguales; además el texto del MGT era de unos 37 mil caracteres en una sola respuesta | v7 | No; resultado no interpretable |
| F14 | Resolutor con MGT | Detenido dos veces por el filtro de seguridad | Transformador (instrucción) | Probable falso positivo por pedir escribir el razonamiento paso a paso | Se quitó esa instrucción | No se repitió |
| F15 | Lab R1, v7 | Ventaja aparente (18,5 contra 41,5 intentos) que no se sostuvo | Medición | Problemas fáciles; un equipo lento decidió la diferencia (ver P08) | R2 con registrador y problemas más difíciles | R2: sin efecto |
| F16 | Lab R2, v7 | Sin efecto: 31/32 contra 32/32; 42 contra 32 intentos de media | Transformador (administración de intentos) | El modelo ya usa simetrías por su cuenta; el control persistía, cambiaba de motor y usaba muchos arranques | v8: persistir, diagnosticar por componente | R3: 22/32 contra 24/32 |
| F17 | Lab R3, v8, P5 (45 puntos en cubo) | 0/4 contra 2/4 | Forma inicial (estructura impuesta) | Impuso simetría donde el óptimo no la tiene | v9: comprobar que el objetivo cabe | **No.** R4 nunca se corrió |
| F18 | Lab R3, v8, P7 (cintura 5, n=60) | 0/4 contra 1/4; variantes con Z_k estancadas en 210 de 212 | Forma inicial (estructura) y frontera de lo válido | Varias versiones de la misma estructura daban el mismo valor; no buscó entre soluciones inválidas | v9: quitar la estructura; buscar entre inválidas | **No** |
| F19 | Lab R3, v8, general | Se rindió antes: unos 75 contra 96 intentos | Medición (decisión de suspender) | Rendirse sin plan de medición | v9: no rendirse mientras queden intentos | **No** |
| F20 | Todas las pruebas de resolver | Con un modelo fuerte, el MGT empata en el mejor caso | Fin o frontera del propio MGT | El MGT no agrega lo que el modelo ya hace; puede quitarle atención | Plan contra sobreajuste aprobado por Dan; v0.6 paso 0 | Pendiente |
| F21 | E1, problema P13 (M07, reconciliar dos fuentes) | 0 en los 9 casos, igual que control y placebo: ajustaron una forma genérica de cruce a A y B juntas y concluyeron "no hay error de calibración" (el sesgo real de B era 19 %) | Medición (verificar la reconciliación) | FF-01 se cumple con cualquier ajuste flexible; IS-06 nunca se disparó porque nada obligaba a separar la medición de la forma | Nada en E1 (brazo sellado). Propuesta v0.7: predicción cruzada y conteo de grados de libertad (ver F22) | Sí, en parte: F22 |
| F22 | E1, problema P19 (S07, sondeo) | La adenda de predicción cruzada no cambió el resultado: 0,12 y 0,07 contra 0,10 y 0,12 del MGT y 0 del control. Predicción sellada (q ≥ 0,5 en 1 de 2) refutada | Transformación (construir la forma) | Un resolutor sí hizo predicción cruzada, pero con la misma forma genérica, que la pasa sin buscar el mecanismo. Ninguno buscó una forma generativa | Nada aún | Exploratorio, 2 réplicas, no es evidencia |
| F23 | E1, todos los problemas | Sin efecto medible: MGT − control −0,001, IC95 [−0,003; 0,000] en 22 casos | Fin o frontera del propio MGT; o transformador (ver P20) | Confirma F20 con problemas nuevos, sellado y calificación ciega. No distingue entre "el MGT no ayuda" y "el resolutor no lo aplicó" | Ninguno | Pendiente con chequeo de manipulación |
| F24 | E2, 10 problemas, 4 brazos | Empate otra vez: v0.7 − control +0,003, IC95 [−0,015; +0,025]; v0.7 − v0.6 en reconciliación +0,007 [−0,019; +0,028] | Fin o frontera del propio MGT; o el lugar donde actúa | El texto leído antes de resolver no cambia lo que hace un modelo fuerte | Borrador v0.7 (sin aprobar) | Sí, en E2: sin efecto |
| F25 | E2, trazas de reconciliación | La operación (predicción cruzada, forma generativa) depende del problema, no del brazo: mismas operaciones en los cuatro brazos de cada problema. Predicción sellada H5 refutada (2 de 6 en v0.7) | Transformación; el MGT no llega al acto | El resolutor hace lo que el problema le pide; el MGT no agrega una operación que el problema no sugiera | Nada aún. Hipótesis E3: intervenir en el ciclo (paso verificable o revisor), no solo instruir | Pendiente |
| F26 | E2, problema E08, brazo v0.7 | Llamó "forma generativa" a un ajuste flexible a·x + b·x² + c·x^1,71: adoptó la palabra de V1 sin el acto | Medición del propio MGT (el resolutor se califica a sí mismo) | Una regla escrita se cumple de palabra si nada la verifica (ver TR-02 "rompe solo de palabra") | Nada aún | Pendiente |
| F27 | E3, problema G05 | El brazo mgt hizo el acto (forma común y conteo de parámetros) y no movió q: 0,825 contra 0,826 del control. Los tres brazos nombraron el efecto de Jensen en 7 de 9 revisiones | Transformación (construir la forma correcta) | Hacer la operación no garantiza encontrar la forma; falta comparar las formas enviadas con la clave | Nada aún | No |

## Fallos de protocolo

| Id | Prueba | Qué pasó | Qué invalida | Qué se cambió |
| --- | --- | --- | --- | --- |
| P01 | Serie 1 completa | 8 trampas: conocía el desenlace en 48 de 50; elegí los casos; armé la lista de supuestos sabiendo el correcto; ajusté el criterio tras cada fallo y lo probé en casos parecidos; un solo evaluador (yo); categorías blandas ("a medias", "con riesgo"); hechos de memoria sin verificar; sin línea base | El 43/5/2 mide describir, no resolver | Serie 2 a ciegas con agentes y calificación independiente |
| P02 | Serie 2 R1 | Un sorteo anterior se descartó porque el agente seleccionador filtró resultados | Ese sorteo | Nuevo sorteo |
| P03 | Serie 2 R2 | La respuesta correcta era la opción (a) en 8 de 10; 2 enunciados filtraban pistas | La pregunta de opción de R2 | Opciones con el mismo detalle y posición sorteada |
| P04 | Serie 2 R1b a R4 | El archivo de títulos de manuscritos estuvo en mi propia carpeta | La pregunta de verdad de R2 a R4 no cuenta; la idea clave sí | Carpetas separadas (no verificado después) |
| P05 | Encuentra el lema | `grades.md` suma 39 y 42; el chat informó 41 contra 40; se perdió la clave de quién era X y quién Y | El resultado exacto | Nada; queda sin resolver |
| P06 | Olimpiada | Sin MGT 84/84: techo; con MGT detenido por el filtro | Toda la prueba | Pruebas más difíciles |
| P07 | Diagnóstico | El MGT corrió en un chat abierto por Dan, todo en una respuesta; el control como agente. El control `prompt_base.md` no consta que se corriera | La comparación 88 contra 112 | Ninguno; motivó la regla de mismas condiciones |
| P08 | Lab R1 | Corridas fuera de registro; 2 contra 2 equipos | Las cifras de intentos | Registrador obligatorio en R2 |
| P09 | Lab R1–R3 | Prompts v7–v9, verificadores, `run.py`, testigos y registros vivían en el sandbox del chat y se perdieron | Reproducir cualquier ronda | Protocolo: todo en /mnt/project-files/mgt/ |
| P10 | Lab R3 | 4 contra 4 equipos: la diferencia 22 contra 24 (6 puntos) tiene un intervalo de confianza de ±22 puntos | Cualquier conclusión de R3 sobre el efecto total | Protocolo: réplicas calculadas |
| P11 | Lab R3, P6 | Valores del MGT 0,907 y 0,912 sin verificar contra el récord (~0,9414) | P6 | Pendiente |
| P12 | Todas las rondas del laboratorio | No consta una predicción sellada del efecto antes de correr | Distinguir predicción de lectura posterior | Protocolo: predicción sellada con huella |
| P13 | Serie 2, laboratorio | Yo diseñé el MGT, elegí los problemas y leí los resultados | Riesgo de sesgo de confirmación | Protocolo: problemas sellados antes de escribir la versión; calificación ciega |
| P14 | E1 piloto y principal | Techo: 16 de 18 problemas con q ≥ 0,92 en los tres brazos; la línea base se calibró con un algoritmo genérico, no con el modelo | Cualquier diferencia en esos problemas | E2: calibrar dificultad contra el mismo modelo sin método |
| P15 | E1 | Contaminación: problemas P02, P04 (piloto) y P08, P09, P10, P17 reconocidos por todos los resolutores (récords publicados) | Esos problemas como prueba de reconciliación | E2: solo problemas generados con parámetros nuevos o sin solución publicada |
| P16 | E1, problema P13 | El sesgo de B casi no se identifica sin conocer la familia generativa; varios resolutores lo dijeron. Además el piso de q (error ≥ 10 % da 0) oculta el gradiente | Leer el problema P13 como fallo puro del MGT | E2: comprobar identificabilidad con un testigo que no use la familia oculta; puntuar la incertidumbre con una regla propia (log o CRPS) |
| P17 | E1 principal | Desvío del plan sellado: réplicas 2 y 3 solo en los 5 problemas sin techo, decidido tras calificar a ciegas la réplica 1 (sin abrir brazos); la réplica 4 no se corrió. La réplica 2 del piloto se preparó y no se corrió | El tamaño planeado (12 × 3 × 4) | E2: regla de parada escrita en el sello |
| P18 | E1 | Aislamiento parcial: mismo usuario de sistema para resolutores y claves; los resolutores podían leer /mnt/project-files; no hay transcripciones de los agentes | La garantía de no-lectura (la auditoría no encontró aperturas sin envío, pero no es prueba de imposibilidad) | E2: usuario o contenedor aparte para las claves; transcripción guardada por corrida |
| P19 | E1 | Las huellas selladas del piloto incluían archivos `__pycache__/*.pyc`, que cambian al ejecutar: 5 desajustes falsos. Excluyéndolos, las 18 claves coinciden | Nada, pero costó una verificación manual | E2: nunca sellar cachés |
| P20 | E1 | Sin chequeo de manipulación: 0 de 22 corridas del brazo MGT dejaron vocabulario del MGT en su trabajo. No sabemos si el resolutor aplicó el método | Atribuir el empate al MGT | E2: traza estructurada obligatoria en el brazo MGT (y su equivalente neutro en placebo) |
| P21 | E1 sondeo | `preparar.py` no conocía el brazo nuevo `mgt_adenda`; las corridas salieron sin método y se corrigieron a mano antes de lanzar | Nada (corregido antes) | Script corregido |
| P22 | E1 | El primer respaldo de claves (cifrado) fue bloqueado; se hizo una copia simple a pedido de Dan | Nada | E2: respaldo previsto en el diseño |
| P23 | E1 | Las horas escritas a mano dentro de las predicciones selladas eran estimaciones y quedaron entre 10 y 14 minutos tarde; las horas de los archivos muestran que cada sello precede al primer envío | Nada, pero un lector podía creer que se selló después | E2: la hora la escribe el script de sellado, no yo |
| P24 | E2 calibración | 13 de 23 candidatos en techo con el modelo solo; las referencias del generador no predijeron el techo (construcción: testigo más débil que el modelo) | Elegir problemas que no miden nada | Calibrar contra el modelo siempre (hecho en E2); generar problemas cuyo error no baje ajustando más |
| P25 | E2 calibración | Una sola corrida por candidato es ruidosa: E21 pasó de 0,32 a 1,00 en los cuatro brazos; E15 de 0,62 a 0,84–0,92 | Elegir problemas por azar | E3: 3 corridas de calibración y mediana |
| P26 | E2 | 4 de 65 corridas detenidas por controles de seguridad de la plataforma antes de enviar; la regla sellada "0 si no hay envío" las contaba como fallas del brazo | Diferencias de ±0,10 sin relación con el brazo | Se reportan las dos lecturas; E3: regla propia para interrupción externa |
| P27 | E2 trazas | Las trazas MGT usan el vocabulario del MGT y delatan el brazo: el ciego queda roto en parte | Clasificación sesgada | E3: reescribir las trazas en lenguaje neutral con otra instancia antes de clasificar |
| P28 | E2 | Una réplica por celda y 8 a 10 problemas: el IC de ±0,02 no distingue efectos pequeños | Potencia baja | E3: al menos 2 réplicas o más problemas, una vez resuelto P24 |
| P29 | E3 calibración | 12 de 15 en techo aunque cada generador mostró un ajuste flexible con q ≤ 0,6. Techo en las tres rondas: E1 16/18, E2 13/23, E3 12/15 | La potencia: quedan 3 problemas | Siguiente ronda: problemas cuya estructura el generador no pueda dar a un modelo, o calibrar contra un resolutor más débil |
| P30 | E2 y E3 | Resolutores escribieron borradores en carpetas compartidas de /tmp (E3: /tmp/e3s, e3w, e3work, 7 corridas; E2: /tmp/e2work además de lo reportado). Un par pudo filtrar dentro de G05 | Poco: el análisis sin esas corridas da lo mismo | Copias en registros/fuera_de_carpeta/; siguiente ronda: /tmp propio por corrida |
| P31 | E3 | Los valores p (permutación) se calcularon después de ver los datos | Nada si se leen como exploratorios | Sellar la prueba estadística junto con las predicciones |
| P32 | E3 | 3 de 72 corridas detenidas por controles de seguridad de la plataforma (E2: 4 de 65) | Una celda de placebo en G14 | Se reportan aparte; no se reintentan |
| P33 | E4 calibración | El límite de uso de 5 horas de la cuenta cortó 31 de 48 corridas antes del primer envío, y el límite de 32 subagentes a la vez dejó 17 sin arrancar | Nada (no hubo datos) | Lanzar en tandas de 30 como máximo y calcular el uso antes de una ronda |
| P34 | E5 calibración | Las 20 primeras corridas del control las detuvieron los controles de seguridad de la plataforma (reasoning_extraction) antes de empezar; 0 envíos. No se reintentaron | Toda la calibración de E5 | Ninguno: es una detención de la plataforma; queda a decisión de Dan |
| P35 | E5 rediseño | Tras P34, E5 deja de pedir bitácora, traza o revisión escrita; solo mide la respuesta final con código. Se pierde la medida directa del acto: que el resolutor use el árbol solo se ve en lo que envía | Medición de E5 | Rediseño aprobado por Dan; criterio de fallo escrito antes de correr |
| P36 | E5 calibración | 10 de 13 problemas en techo con el control (quinta ronda seguida en techo); H6 refutada | La potencia: quedan 3 problemas | Siguiente ronda: problemas que el resolutor no pueda recordar |
| P37 | E5 | El resolutor reconoce y nombra la ley en 60 de 69 corridas: el disfraz (variables neutras, constantes cambiadas) no basta | Toda la prueba mide recuerdo, no descubrimiento | Ver estado.md: opciones para la siguiente prueba |
| P38 | E5 | En los 3 problemas bajo el techo la forma enviada era la verdadera en las 27 corridas (18 principales y 9 de calibración); q bajó por el valor de constantes que los datos no fijan o por la precisión del ajuste | q mezcla forma y constantes | Siguiente ronda: calificar la forma reajustando sus constantes con el mismo procedimiento que el testigo, y reportar las constantes aparte |

## Fallos de documentación

| Id | Dónde | Qué pasó | Qué se cambia |
| --- | --- | --- | --- |
| D01 | `modelo/MGT.md`, Parte 4 | Menciona "laboratorio R2 y R3": el MGT es un modelo general y no debe citar pruebas | v0.7: quitar; la evidencia vive en `historial.md` y aquí |
| D02 | `modelo/MGT.md`, correspondencias de TD-03 | "(una ronda)" | v0.7: quitar |
| D03 | `modelo/MGT.md` | Referencia a Bohr como ejemplo | v0.7: quitar o volver abstracta |
| D04 | `modelo/MGT.md` | Menciones al Consolidado y "Aún no se ha probado" | v0.7: quitar; el estado de prueba va en `historial.md` |
| D05 | `E2/informe.md`, Aislamiento | Reportó /tmp/e2_solve.py y /tmp/e2s/ pero no /tmp/e2work/ (corridas de E2, 11:42–11:46) ni /tmp/e2w/ (09:22–09:46, origen no identificado) | Corregido aquí; copias en E2/registros/fuera_de_carpeta/ |

## Lecturas de conjunto

1. **El MGT ve, no construye.** F03, F09, F10, F11 y F12 están en la transformación: ubicar la barrera funciona; construir la pieza no.
2. **Una forma encierra fuera de su frontera.** F01, F17 y F18 son el mismo fallo en física y en combinatoria.
3. **Rendirse es una mala medición.** F06 y F19: decidir antes de que exista la medición que distingue.
4. **Los mejores resultados aparentes tenían defectos de protocolo.** Serie 1 (P01), olimpiada (P06), Lab R1 (P08). El único resultado positivo sin defecto conocido es S2 R4 (F10), con 10 problemas y sin réplicas.
5. **Los cambios de v9 nunca se probaron.** La v0.6 los absorbe; probarlos es la primera tarea de la ronda E1 del programa nuevo.
6. **E1 confirma el empate con un protocolo más limpio, pero no lo explica.** F23 y P20: sin chequeo de manipulación no se separa "no ayuda" de "no se aplicó".
7. **Cuando hay una trampa real, los tres brazos caen igual.** F21: el fallo es del modelo de razonamiento compartido, y el MGT no lo corrigió. F22: una regla añadida tampoco. Lo que falta es construir el mecanismo, otra vez la lectura 1.
8. **E2 confirma la lectura 7 desde otro ángulo.** Con problemas nuevos, calibrados y cuatro brazos, el MGT no cambia el q ni el acto: cada problema decide la operación. El borrador v0.7 dice lo correcto (F21, F22) pero se cumple de palabra (F26). La siguiente prueba no debe cambiar más el texto, sino el lugar donde el MGT actúa (F25).
9. **E3 encuentra el primer cambio real de conducta.** Puesto dentro del ciclo como revisión obligatoria, el MGT hizo el acto en 9 de 9 corridas (placebo 1, control 0), donde el texto previo de E2 no lo lograba (F25, F26). El efecto en q es pequeño (+0,019, en el empate predicho) y viene de G07 y G14; en G05 el acto no bastó (F27). El cuello de botella ya no es el MGT sino el techo de los problemas (P29).
