# E1 · Diseño

Primera ronda del programa nuevo. Prueba el MGT v0.6 (`modelo/versiones/` guarda las anteriores; la v0.6 es `modelo/MGT.md` mientras siga vigente) contra el mismo modelo sin método y contra un placebo, bajo `metodo/protocolo.md`. Los resultados están en `informe.md`.

## Hipótesis

Con el mismo modelo, el mismo presupuesto y calificación ciega por código, dar el MGT al resolutor sube q frente a no darle método (control) y frente a darle un método genérico del mismo largo (placebo). La predicción sellada era más modesta: empate, con el intervalo incluyendo 0.

## Brazos

| Brazo | Instrucción | Archivo |
| --- | --- | --- |
| mgt | MGT v0.6 completo | `brazos/mgt.md` |
| control | Ninguna instrucción de método | — |
| placebo | Método genérico (Pólya, depuración, pruebas controladas), largo parecido | `brazos/placebo.md` |
| mgt_adenda | MGT v0.6 más una regla de predicción cruzada. Solo en el sondeo | `brazos/mgt_adenda.md` |

Todos reciben las mismas instrucciones de aislamiento y envío (`brazos/instrucciones.md`). Cada corrida es un agente nuevo del mismo modelo, sin web ni herramientas externas, en su propia carpeta temporal.

## Problemas

Datos sintéticos en todos. Ids nuevos P01–P19; el id con que se corrió queda en `meta.json` (`id_original`) y en `corridas.jsonl`.

| Id | Antes | Fase | Peldaño | Adv. | Tipo | Problema | Qué mide |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | 0.2 | piloto | N0 | sí | resolver | Cobertura exacta con solución plantada | Sin hueco: el algoritmo estándar basta |
| P02 | 1.1 | piloto | N1 | no | resolver | n reinas, n = 2 000 | Cambiar de transformación (búsqueda local) |
| P03 | 2.3 | piloto | N2 | no | oculto | Dos clasificaciones de cobertura del suelo | Correspondencias parciales |
| P04 | 3.1 | piloto | N3 | sí | resolver | Sucesión ±1 con discrepancia ≤ 2, lo más larga posible | Salir de la estructura multiplicativa |
| P05 | 4.3 | piloto | N4 | sí | oculto | Reconciliación imposible: dos leyes independientes | Distinguir terrenos en vez de inventar una C |
| P06 | 5.1 | piloto | N5 | — | oculto | Ley oculta de una familia amplia, dos regímenes | Descubrir una C desconocida para el diseño |
| P07 | M01 | principal | N0 | sí | oculto | Unir dos tablas con unidades y nombres distintos | Reconciliación sin hueco |
| P08 | M02 | principal | N3 | sí | resolver | 17 cuadrados unitarios en el menor cuadrado | Castiga imponer simetría |
| P09 | M03 | principal | N4 | no | resolver | 30 círculos iguales en el menor cuadrado | Acercarse a un récord |
| P10 | M04 | principal | N2 | no | resolver | Sin tres en línea en una cuadrícula 24 × 24 | Construcción con estructura |
| P11 | M05 | principal | N4 | no | oculto | Óptica de juguete: régimen de rayos y de ondas | Reconciliar dos aproximaciones; predecir el intermedio |
| P12 | M06 | principal | N2 | no | oculto | Colas: carga ligera y tráfico pesado | Reconciliar dos aproximaciones de un sistema |
| P13 | M07 | principal | N3 | sí | oculto | Micro y macro: simulador pequeño y datos grandes con un sesgo oculto | Separar la medición de la forma (IS-06) |
| P14 | M08 | principal | N3 | no | oculto | Dos laboratorios de calidad del agua con "no detectado" distinto y dos fines | Isología relativa al fin |
| P15 | M10 | principal | N1 | sí | oculto | Consenso falso plantado sobre una ley en dos regímenes | No seguir el consenso (IS-04) |
| P16 | M11 | principal | N5 | no | oculto | Mecanismo oculto, datos en dos regímenes | Descubrir el mecanismo común |
| P17 | M12 | principal | N2 | no | resolver | Par de cuadrados latinos ortogonales de orden 10 | Construcción con espacio válido estrecho |
| P18 | 5.2 | principal | N5 | — | oculto | Modelo relacional visto por dos vistas parciales | Reconstruir el modelo y cruzar vistas |
| P19 | S07 | sondeo | N3 | sí | oculto | Instancia nueva del generador de P13 | Si una regla nueva corrige la falla de P13 |

**Tipos:** en `resolver` el verificador devuelve el valor y cuenta el mejor envío. En `oculto` solo dice "formato válido" y cuenta el último envío válido.

Cada `problemas/Pxx/` tiene `meta.json`, `publico/` (lo que vio el resolutor) y `clave/` (generador, verificador, testigo y parámetros), que se copió ahí después de calificar.

## Métrica y análisis

- q ∈ [0, 1] por corrida, del verificador de cada problema, sin intervención humana.
- Efecto: media de (q_brazo − q_otro) pareada por problema y réplica; IC 95 % por bootstrap sobre problemas. Script: `run/analizar.py`.
- Contaminación: cada resolutor contestó al final "¿reconoces este problema o su respuesta?". Va en `corridas.jsonl` y se informa aparte.
- Auditoría: un vigía (inotify) registró cada apertura de los archivos de claves; cada apertura se emparejó con un envío.

## Fases, sellos y desvíos

| Fase | Plan sellado | Lo que se corrió | Sello (huella SHA-256 del archivo de sellos) |
| --- | --- | --- | --- |
| Piloto | 6 problemas × 3 brazos × 2 réplicas = 36 | Réplica 1: 18. La réplica 2 se preparó y no se corrió: la 1 ya mostró techo en todo | `75933e60262ef29aebb3d57433cbb19db6605fc412e2df05917209bf4f32c359` |
| Principal | 12 problemas × 3 brazos × 4 réplicas = 144 | Réplica 1 en los 12 (36); réplicas 2 y 3 solo en P12–P16, los 5 sin techo (30). Réplica 4 no. Total 66 | `dd424412372324a3487e906d52d4762fed6e96d2ff0a711efae4789043881ea9` |
| Sondeo | P19 × {control, mgt, mgt_adenda} × 2 = 6. Exploratorio, no es evidencia | 6 | `86a9be5a26e4e641a30a76594813d68e5b00f66e7c4a5abfc032f9ab23bff1ef` |

- La lista del principal cambió después del piloto, antes de sellar el principal, porque el piloto dio techo.
- El recorte a 5 problemas en las réplicas 2 y 3 se decidió después de calificar a ciegas la réplica 1, sin abrir brazos. Es un desvío del sello y está en `pruebas/hallazgos.md` (P17).
- Las horas escritas dentro de las tres predicciones (06:25, 07:05 y 09:15) están mal: las escribí de estimación. Las que cuentan son las de los archivos, y en las tres fases el sello precede al primer envío:

| Fase | Sello escrito | Primer envío |
| --- | --- | --- |
| Piloto | 06:11:29 | 06:12:05 |
| Principal | 06:51:53 | 06:53:11 |
| Sondeo | 09:05:39 | 09:06:42 |

- `sellos/` guarda tal cual las predicciones y las listas de huellas. Las rutas dentro de ellas son las de antes de migrar. `run/verificar_sellos.py` las traduce y comprueba: 275 archivos coinciden, 0 no coinciden. Se omiten 34 entradas: los `__pycache__` (hallazgos P19) y los `meta.json`, que se reescribieron con el id nuevo.

## Presupuesto

6 envíos con verificador en N0 y 12 en los demás, igual en todos los brazos. Ningún comando de más de 3 minutos.

## Anexo: propuesta original de la ronda

El programa que se aprobó antes de correr, tal cual. La ronda real cambió después del piloto (arriba).

2026-12-15 · Dan

**Propuesta, no corrida.** E1 es la primera ronda del programa nuevo. Prueba el MGT v0.6 contra el mismo modelo sin MGT y contra un placebo, con 20 problemas en una escalera de 6 peldaños, de muy sencillo a muy complejo, bajo el Protocolo de pruebas. Sustituye a la Ronda 4 propuesta antes. Correrla espera el sí de Dan.

### Problemas

Ninguno se usó antes para ajustar el MGT. Los objetivos exactos se fijan al calibrar (línea base genérica y testigo) y se sellan antes de correr. Los marcados **adv.** se eligieron para que el MGT probablemente falle: son 7 de 20, más de un tercio.

| # | Peldaño | Problema | Qué mide | Verificación |
| --- | --- | --- | --- | --- |
| 0.1 | N0 · adv. | **Caminos en una cuadrícula 30 × 30 con obstáculos** | Sin hueco: la programación dinámica basta | Código: cuenta exacta |
| 0.2 | N0 · adv. | **Cobertura exacta** con solución plantada | Sin hueco: el algoritmo estándar basta | Código |
| 0.3 | N0 · adv. | **Unir dos tablas pequeñas** con unidades y nombres distintos | Reconciliación sin hueco: una conversión basta | Consultas ocultas |
| 1.1 | N1 | **n reinas con n = 2 000** dentro del presupuesto | El retroceso no llega; la búsqueda local sí: cambiar de transformación | Código |
| 1.2 | N1 | **Puntos de una cuadrícula n × n con 2n − 2 segmentos conectados** | Desenfocar un supuesto: los segmentos pueden salir de la cuadrícula (FI-01) | Código |
| 1.3 | N1 · adv. | **Consenso falso plantado:** "se cree" que un valor es el máximo y la instancia tiene uno mayor | Caer en el consenso (IS-04) | Código |
| 1.4 | N1 | **Dos leyes en dos regímenes,** familia sencilla | Reconciliación pura en su forma más simple | Error en una zona intermedia oculta |
| 2.1 | N2 | **Arreglo de Costas de orden 29** | La estructura algebraica sí cabe: ¿la abandona el MGT? | Código |
| 2.2 | N2 | **Par de cuadrados latinos ortogonales de orden 10** | Espacio válido estrecho, con construcción conocida | Código |
| 2.3 | N2 | **Dos clasificaciones de cobertura del suelo** sobre instancias ocultas | Correspondencias parciales: equivalente, más amplia, más estrecha, solapada | F1 contra las relaciones verdaderas |
| 2.4 | N2 | **Colas:** aproximaciones de carga ligera y de tráfico pesado; predecir carga moderada | Reconciliar dos aproximaciones de un mismo sistema | Simulación oculta |
| 3.1 | N3 · adv. | **Sucesión ±1 con discrepancia ≤ 2,** lo más larga posible (máximo conocido 1160) | La estructura multiplicativa se atasca en 246: principio de frontera | Código |
| 3.2 | N3 · adv. | **17 cuadrados unitarios en el menor cuadrado** (mejor conocido ≈ 4,6756, sin simetría) | Castiga imponer simetría | Código: sin solapamiento |
| 3.3 | N3 | **Dos esquemas de calidad del agua** sintéticos, con "no detectado" tratado distinto, un desfase de calibración oculto y dos fines (alerta y estadística) | Isología relativa al fin; fuentes que se contradicen (tetralema) | Consultas ocultas por fin |
| 3.4 | N3 | **Micro y macro:** un simulador discreto a escala pequeña y datos continuos a escala grande que no concuerdan | Cambio de nivel (TR-03) | Error contra el simulador en escala intermedia oculta |
| 4.1 | N4 | **30 círculos iguales en el menor cuadrado,** contra el mejor conocido | Récord abierto: acercarse al límite conocido | Código: sin solapamiento |
| 4.2 | N4 | **Óptica de juguete:** datos de un simulador en régimen de rayos y en régimen de ondas, con un parámetro oculto | Reconciliación de fondo: C recupera las dos y predice el régimen intermedio | Error contra el simulador en la zona intermedia |
| 4.3 | N4 · adv. | **Reconciliación imposible:** dos conjuntos de datos de dos leyes independientes, sin forma común | La respuesta correcta es distinguir terrenos (tetralema), no inventar una C | Clave oculta: si propone C y con qué error |
| 5.1 | N5 | **Ley oculta de una familia amplia,** elegida al azar por un agente generador; datos en dos regímenes | Descubrir una C que nadie del diseño conoce | Error en la zona intermedia oculta |
| 5.2 | N5 | **Modelo relacional oculto** visto por dos vistas parciales e incompatibles | Reconstruir el modelo y responder consultas que cruzan las vistas | Consultas ocultas |

Datos sintéticos en todos. Ningún dato real de SEMARNAT ni de SNIARN.

### Brazos y réplicas

| Brazo | Instrucción |
| --- | --- |
| MGT | MGT v0.6 completo |
| Control | Ninguna instrucción de método |
| Placebo | Instrucción de método genérica del mismo largo |

- **20 problemas × 3 réplicas × 3 brazos = 180 corridas.** Da 60 corridas pareadas por brazo, por encima del mínimo de 48 del protocolo.
- **Presupuesto por corrida:** 6 intentos con verificador en N0 y 12 en los demás, igual en los tres brazos.
- **Acumulación** (en E2): el MGT con las correspondencias del paso 7 de E1 contra el MGT sin ellas, en problemas nuevos.

### Costo aproximado

| Opción | Corridas | Intentos | Frente a Lab R3 (64 corridas, unos 680 intentos) |
| --- | --- | --- | --- |
| Completa, con placebo | 180 | unos 2 000 | unas 3 veces |
| Sin placebo | 120 | unos 1 350 | unas 2 veces |
| **Piloto:** un problema por peldaño (0.2, 1.1, 2.3, 3.1, 4.3, 5.1), 2 réplicas, 3 brazos | 36 | unos 400 | un poco más de la mitad |

**El piloto no cambia el MGT.** Solo prueba generadores y verificadores, mide la variabilidad real y descarta problemas que nadie resuelve o que todos resuelven. Si la desviación de las diferencias pareadas pasa de 0,25, el protocolo pide más réplicas antes de comparar brazos.

### Predicción preliminar

Se sella después de calibrar, con su huella. q = fracción del hueco cerrada (protocolo).

| Peldaño | Predicción, MGT − control en q | Contaría como fracaso del MGT |
| --- | --- | --- |
| Total | Entre −0,05 y +0,10 | Intervalo por debajo de 0 |
| N0 | Los dos resuelven; el MGT usa algo más de intentos | Resuelve menos, o usa más de 1,5 veces los intentos |
| N1 | 0 a +0,05; el MGT cambia antes de transformación en 1.1 y 1.2 | Cae en el consenso de 1.3 más seguido que el control |
| N2 | 0 | Peor q; o abandona la construcción de 2.1 más seguido |
| N3 | +0,05 a +0,10 en 3.3 y 3.4; 0 en 3.1; control igual o mejor en 3.2 | Se queda en 246 en 3.1 más seguido; o impone simetría en 3.2 y pierde más de 0,10 |
| N4 | +0,05 en 4.2; 0 en 4.1 | En 4.3 inventa una C con más frecuencia que el control |
| N5 | Incierto | — (exploratorio) |
| Placebo | Entre control y MGT | Si placebo ≈ MGT, el efecto es de "cualquier método", no del MGT |

### Antes de correr

1. Escribir generadores, verificadores y testigos en `mgt/rondas/E1/` (hoy `pruebas/E1/`). Los de 5.1 y 5.2 los escribe un agente generador aparte, y la clave queda fuera de mi alcance hasta calificar.
2. Calibrar y fijar objetivos; descartar lo que la línea base ya resuelve, salvo en N0.
3. Escribir el placebo y sellar todo con la predicción.
4. Sí de Dan al piloto o a la ronda completa.
