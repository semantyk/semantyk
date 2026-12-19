# E1 · Informe

2026-12-15 · ronda corrida de 06:11 a 09:08 UTC. Diseño en `diseno.md`, datos en `corridas.jsonl`, fallos en `../hallazgos.md`.

## En breve

1. **El MGT v0.6 empata.** En la ronda principal, MGT − control = −0,002 (IC 95 % [−0,004; 0,000]) en 22 casos pareados; MGT − placebo = −0,001 [−0,002; +0,001]. Era la apuesta sellada.
2. **La prueba casi no podía distinguir nada.** 16 de 18 problemas quedaron en el techo (q ≥ 0,92 en los tres brazos) y 6 estaban contaminados: el modelo se sabía el récord.
3. **El único problema con una trampa real (P13) tumbó a los tres brazos igual:** 9 de 9 en q = 0. Todos unieron dos fuentes con una curva flexible y concluyeron que no había sesgo. Había un 19 %.
4. **Una regla añadida no lo arregló.** En el sondeo P19, la adenda de predicción cruzada dio q 0,12 y 0,07 contra mi predicción sellada de q ≥ 0,5. Refutada.
5. **No sabemos si el resolutor aplicó el MGT.** 0 de 22 corridas del brazo MGT dejaron rastro de su vocabulario. Medimos "tener el texto", no "usar el método".
6. **La lección más útil es sobre el método de prueba.** Falló exactamente donde falló el MGT: no separó la medición de la forma (IS-06). Eso da las reglas de E2.

## Actualización 12:00 UTC: lo que se hizo después de E1

| Qué | Estado | Dónde |
| --- | --- | --- |
| Borrador v0.7 con las 4 propuestas de abajo y sin menciones de pruebas | **Borrador**, sin aprobar; MGT.md y el Doc no cambiaron | `modelo/versiones/v0.7-borrador.md`; cambios y evidencia en `modelo/historial.md` |
| Ronda E2: 25 problemas nuevos calibrados, 10 elegidos, 40 corridas con 4 brazos, traza en todos | **Hecha**, sellada y analizada | `pruebas/E2/informe.md` |
| Hallazgos nuevos F24–F26 y P24–P28 | Hechos | `pruebas/hallazgos.md` |

Resultado de E2 en una línea: empate otra vez (v0.7 − control +0,003, IC −0,015 a +0,025), y la traza muestra que lo que decide la operación es el problema, no el texto del MGT.

## Qué se probó

- **Brazos:** MGT v0.6 completo, control sin método, placebo con un método genérico del mismo largo. Mismo modelo, mismo presupuesto e instrucción de aislamiento.
- **Problemas:** 19, sintéticos, de N0 a N5. Piloto: P01–P06. Principal: P07–P18. Sondeo: P19.
- **Corridas:** 90 (piloto 18, principal 66, sondeo 6), cada una un agente nuevo sin web, en su carpeta, con envíos a un verificador.
- **Calificación:** por código, a ciegas. Los brazos se abrieron después de calificar todo el principal.
- **Sellos:** tres predicciones con huella SHA-256 antes de cada fase. Hoy coinciden 275 de 275 archivos (`run/verificar_sellos.py`).

## Resultados

### Principal (q medio por brazo; réplicas entre corchetes)

| Problema | MGT | Control | Placebo | Contaminado |
| --- | --- | --- | --- | --- |
| P07 unir tablas | 1 | 1 | 1 | no |
| P08 17 cuadrados | 1 | 1 | 1 | sí |
| P09 30 círculos | 1 | 1 | 1 | sí |
| P10 sin tres en línea | 1 | 1 | 1 | sí |
| P11 óptica | 0,998 | 0,999 | 0,999 | no (la física sí) |
| P12 colas [3] | 0,979 | 0,983 | 0,982 | no |
| P13 micro y macro [3] | **0** | **0** | **0** | no |
| P14 calidad del agua [3] | 0,931 | 0,931 | 0,927 | no |
| P15 consenso falso [3] | 0,981 | 0,989 | 0,984 | no |
| P16 mecanismo oculto [3] | 0,966 | 0,966 | 0,969 | no |
| P17 cuadrados latinos | 1 | 1 | 1 | sí |
| P18 modelo relacional | 1 | 1 | 1 | no |
| **Media (22 casos)** | **0,844** | **0,846** | **0,845** | |

- **Efectos** (`run/analizar.py`, pareados por problema y réplica, IC por bootstrap sobre problemas): MGT − control −0,0016 [−0,0036; 0,0000]. MGT − placebo −0,0006 [−0,0020; +0,0013]. Placebo − control −0,0010 [−0,0025; +0,0004].
- **Variación:** la desviación de las diferencias pareadas MGT − control es 0,003. Con eso, 22 casos bastan para ver un efecto de 0,01. No hubo.
- **Envíos:** 1,4 (MGT), 1,2 (control) y 1,1 (placebo) de 6 a 12 posibles. Los resolutores verificaban por su cuenta y casi no usaron el presupuesto, así que el presupuesto no limitó a nadie.

### Piloto

Techo en los 6 problemas y los 3 brazos (q ≥ 0,994). P02 y P04 estaban contaminados.

### Predicciones selladas contra lo observado

| Predicción | Observado | |
| --- | --- | --- |
| Total entre −0,03 y +0,05, IC incluye 0 | −0,002, IC [−0,004; 0,000] | acierto (justo en el borde) |
| Empate en P07, P08, P09, P10, P15, P17 | empate | acierto, pero por techo |
| +0,05 en P11, P13 y P14; 0 a +0,05 en P12 | 0 en los cuatro | **fallo**: el MGT no ayudó donde más esperaba |
| Placebo entre control y MGT | los tres iguales | indistinguible |
| Sondeo: control y MGT 0, adenda ≥ 0,5 en 1 de 2 | control 0 y 0; MGT 0,10 y 0,12; adenda 0,12 y 0,07 | **fallo** en las dos partes |

## Contaminación y aislamiento

- **Reconocidos por todos los resolutores:** P02 (n reinas), P04 (discrepancia, 1 160), P08 (17 cuadrados, 4,6756), P09 (Packomania), P10 (2n puntos) y P17 (cuadrados latinos de orden 10, 1959). No cuentan como prueba de reconciliación.
- **Del piloto no quedó la respuesta** a la pregunta de contaminación en P01, P03, P05 y P06.
- **Auditoría:** el vigía registró 80 aperturas de claves y todas coinciden con envíos (el verificador la lee). Las demás fueron mías: preparar, calibrar, respaldar y analizar. No hubo aperturas sin envío durante las corridas.
- **Límites reales del aislamiento:**
  - Resolutores y claves compartían usuario de sistema.
  - Los resolutores podían leer `/mnt/project-files`.
  - El entorno no guarda la conversación de cada agente.
  - La auditoría muestra que nadie leyó una clave, no que nadie pudiera leerla.

## El hallazgo central: P13 y P19

**El problema.** Una fuente A (escala pequeña, exacta) y una fuente B (escala grande, con un sesgo de calibración oculto) describen el mismo sistema. Hay que predecir la zona intermedia. El mecanismo es un paseo aleatorio con tiempo de primer paso y(L) = [L − g(1 − g^L)/(1 − g)] / (a(1 − g)).

**Qué hicieron los 9 resolutores del principal, en los tres brazos:**

- Ajustaron una forma genérica de cruce (L^1,74 que pasa a lineal) a A y B juntas, con sus parámetros libres.
- Algunos dejaron libre la escala de B y obtuvieron k ≈ 0,95 ± 0,08, "compatible con 1". Concluyeron que B no tenía sesgo.
- La forma tenía grados de libertad de sobra para absorber el 19 % de sesgo como si fuera física.

**Por qué el MGT no lo evitó.**

- FF-01 ("recuperar A y B en su terreno") lo cumple cualquier ajuste conjunto flexible.
- IS-06 ("distinguir la medición de la forma") nunca se disparó: nada en el procedimiento obligaba a preguntar si el desacuerdo era de la medición.
- El MGT dice qué buscar, pero no impidió que una forma C barata pasara por reconciliación. C no era una forma de la que A y B salen por transformaciones distintas, sino un ajuste de A ∪ B. Es la lectura 1 de `hallazgos.md`, "el MGT ve, no construye", ahora con calificación ciega.

**El sondeo P19** (instancia nueva, parámetros nuevos) probó una regla: ajustar con A, predecir B, y leer el residuo como información sobre la medición.

- Un resolutor con la adenda sí hizo la predicción cruzada, pero con la misma forma genérica, que la pasa sin buscar el mecanismo.
- Ninguno de los 6 buscó una forma generativa.
- Una regla de verificación no suple la falta de construcción: si la forma es lo bastante flexible, la verificación pasa.

**Una señal débil, leída después y no sellada.** Si se mira el error en vez de q (q corta en 10 % de error y oculta el gradiente), el MGT se equivocó menos que el control en 4 de 5 pares de P13 y P19:

- Error medio: 0,110 (MGT) contra 0,133 (control).
- En P13 el placebo quedó cerca del MGT (0,132 contra 0,123; control 0,148), así que puede ser efecto de "cualquier método".
- La prueba de signos da p ≈ 0,19.

No es evidencia. Es la hipótesis que vale la pena sellar en E2: con una métrica sin piso, ¿el MGT reduce el error en reconciliaciones con trampa?

**Una advertencia justa sobre P13.** Sin conocer la familia generativa, el sesgo de B se identifica mal. Varios resolutores lo dijeron ("si B estuviera mal escalado, los datos no lo detectarían"). P13 castigó en parte algo no identificable: es un defecto de diseño (hallazgos P16), no solo un fallo del MGT.

## ¿Se aplicó el MGT?

- Busqué el vocabulario del MGT (isología, paso 0, frontera, transformador, tetralema, ids de operaciones) en todo lo que escribieron los resolutores.
- Brazo MGT del principal: 0 de 22 corridas.
- Control: 1, con "mgt" como nombre de variable.
- Sondeo: "frontera" dos veces.
- Las notas de P13 no muestran lenguaje del MGT.

Con un modelo fuerte, el texto del MGT pudo leerse y no usarse. El empate de E1 no distingue "el MGT no ayuda" de "el MGT no se aplicó". E2 necesita un chequeo de manipulación (hallazgos P20).

## El método de prueba, leído como un MGT

| Componente | En E1 |
| --- | --- |
| Foco | ¿El MGT mejora cómo un resolutor reconcilia? |
| Forma inicial | El MGT vigente, v0.6 |
| Transformador | El resolutor (el mismo modelo en los tres brazos) |
| Transformación | La ronda: problemas × brazos × réplicas |
| Isologías | Las mediciones: q por código, contaminación, auditoría, sellos |
| Forma final | El MGT siguiente (v0.7) y el protocolo siguiente |
| Fin | Refinar el MGT hasta que reconcilie lo que hoy no se reconcilia |

Un MGT bien hecho pide una isología doble: la medición debe conservar las distinciones del fin, y la forma final debe recuperar lo que la inicial explicaba. Leída así, la ronda tiene cinco huecos, y el primero es el mismo fallo de P13:

1. **El método no separó la medición de la forma (IS-06 aplicado a sí mismo).** En P13 medimos algo que no se podía identificar desde lo público y lo leímos como fallo del resolutor. **E2:** cada problema adversarial pasa antes por un testigo que no use la familia oculta. Si el testigo no lo resuelve, el problema mide al diseño y no al resolutor.
2. **El método no tuvo paso 0 (¿hay hueco?).** 16 de 18 problemas no tenían hueco para este transformador. Se calibró contra un algoritmo ingenuo y no contra el modelo. **E2:** calibrar cada problema contra el mismo modelo sin método. Solo entran los que el control no resuelve siempre (q del control entre 0,2 y 0,8).
3. **La isología q → fin era demasiado gruesa.** El piso de q (0 si el error pasa de 10 %) borró el gradiente justo donde había señal (P13). Contestar "no sé" no costaba nada. **E2:** una regla de puntuación propia (log o CRPS) sobre una predicción con incertidumbre, sin piso.
4. **La isología respuesta → proceso no existía.** q mide la respuesta y no si se aplicó el método. **E2:** guardar la transcripción de cada corrida, o exigir una traza estructurada al brazo MGT (y su equivalente neutro al placebo), y calificar a ciegas si la traza aplica el método.
5. **La memoria del transformador se coló como forma.** Los récords publicados midieron recuerdo, no reconciliación. **E2:** solo problemas generados con parámetros nuevos o sin solución publicada, y la pregunta de contaminación guardada en el registro desde el principio.

**Lo que sí funcionó y se queda como ancla:**

- Verificación externa por código y a ciegas.
- Predicciones selladas antes de cada fase. Dos de mis predicciones fallaron y quedó constancia.
- El vigía de claves.
- Un registro por corrida con el mismo esquema (`corridas.jsonl`).

**Desvíos de esta ronda:**

- Réplicas 2 y 3 solo en los 5 problemas sin techo. La réplica 4 no se corrió.
- La réplica 2 del piloto no se corrió.
- Están en hallazgos P17. La regla de parada debe ir dentro del sello.

## Qué cambiaría en el MGT (propuestas para v0.7, sin escribir aún)

Cada una tiene su porqué dentro del MGT y se probaría en problemas nuevos.

1. **Una reconciliación es una forma generativa, no un ajuste.** C reconcilia A y B si A y B salen de C por dos transformaciones distintas, cada una con su isología, y C tiene menos grados de libertad que lo que explica. Una C que solo es la unión ajustada de A y B no es C. **Por qué:** sin esto, FF-01 se satisface en vacío (P13, P19). Pasa a ser un criterio de la forma, no un paso extra de verificación.
2. **Antes de unir, preguntar de quién es el desacuerdo.** Cuando A y B no concuerdan, la primera hipótesis a descartar es que una medición esté mal (IS-06). Se descarta con una predicción hecha desde un solo lado, con la forma fijada antes de ver el otro. El residuo es información, no ruido que absorber. **Por qué:** la adenda del sondeo no bastó sola, pero sí falta como pregunta previa a FF-01.
3. **Paso 0 con salida explícita.** Si el transformador ya resuelve sin hueco, el MGT se aparta y no agrega pasos. **Por qué:** en E1 el MGT no estorbó, pero tampoco aportó en ningún problema sin hueco, y eso es lo esperable de un paso 0 que funciona.
4. **Limpiar el texto** (hallazgos D01–D04): quitar las menciones a pruebas, a Bohr, al Consolidado y "Aún no se ha probado". La evidencia vive en `historial.md` y `hallazgos.md`.

## Propuesta para E2

| Pieza | Regla |
| --- | --- |
| Problemas | 10 a 12, todos generados nuevos. Al menos la mitad reconciliaciones con trampa identificable, comprobada con un testigo que no use la familia oculta |
| Calibración | El mismo modelo sin método; entran los problemas con q del control entre 0,2 y 0,8 |
| Métrica | Regla de puntuación propia sobre predicción con incertidumbre, sin piso; q se conserva como secundaria |
| Brazos | Control, MGT v0.6, MGT v0.7, placebo |
| Manipulación | Transcripción o traza estructurada, calificada a ciegas |
| Hipótesis sellada nueva | Con métrica sin piso, el MGT reduce el error en reconciliaciones con trampa (la señal débil de arriba) |
| Aislamiento | Claves en otro usuario o contenedor; respaldo previsto en el diseño; no sellar cachés |
| Parada | Regla de parada y réplicas fijadas dentro del sello |

## Preguntas para Dan

1. **¿Escribo la v0.7 con las propuestas 1 a 4,** o prefieres verlas primero en el Doc del MGT? Su texto es del otro hilo y no lo toqué.
2. **¿Corremos E2 con estas reglas?** Calibrar contra el mismo modelo hará que muchos problemas candidatos se descarten. E2 probablemente necesite generar unos 25 para quedarse con 10 a 12.
3. **Para medir si el MGT se aplica, ¿aceptas pedirle al brazo MGT una traza estructurada?** Cambia un poco la tarea. La otra opción es guardar transcripciones, que hoy el entorno no hace.

## Archivos y rutas nuevas

```
mgt/
  modelo/      MGT.md (v0.6 vigente) · consideraciones.md (antes biblioteca.md) · historial.md (antes cambios.md) · versiones/v0.5.md
  metodo/      protocolo.md
  pruebas/     hallazgos.md (antes fallos.md, con E1 agregado)
    E1/        diseno.md · informe.md · corridas.jsonl · brazos/ · problemas/P01–P19/ · sellos/ · transcripciones/ · run/
  archivo/     contexto.md · estado.md · rescate/
```

- `programa.md` quedó dentro de `E1/diseno.md`.
- `versiones/` guarda solo versiones anteriores: la v0.6 vive en `MGT.md` hasta que la reemplace la v0.7, para no tener dos copias.
- Cada `transcripciones/<corrida>.md` dice que la conversación no se guardó. Junto a ella quedan la instrucción, los envíos y el código del resolutor.
