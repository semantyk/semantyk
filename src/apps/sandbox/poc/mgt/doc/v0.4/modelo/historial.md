# MGT: registro de cambios v0.5 → v0.6

2026-12-15 · Dan

La v0.6 no trae evidencia nueva: reorganiza lo aprendido en una sola instrucción y agrega cuatro piezas inferidas que hay que probar. Cada cambio dice su porqué dentro del MGT y la fuerza de su evidencia.

**Fuerza:** fuerte = a ciegas, con control y réplicas suficientes (ninguna todavía) · moderada = a ciegas o verificada por código, con pocos casos · débil = desenlace conocido o calificación propia · inferida = deducida del marco o de lo que hizo el equipo sin MGT, sin probar.

## Cambios

| # | Cambio | Porqué en términos del MGT | Viene de | Evidencia |
| --- | --- | --- | --- | --- |
| C1 | Un solo texto ejecutable: marco + criterio + biblioteca | La forma final de cada versión debe conservarse entera para la siguiente; v7–v9 se perdieron porque solo existían en un sandbox | Pérdida de v7–v9 | Hecho |
| C2 | **Paso 0: ¿hay hueco?** Sin hueco, se resuelve directo | Sin falla de la doble isología no hay operación que aplicar; el MGT también es una forma con frontera | Lab R1–R2 sin efecto en problemas que el modelo ya resolvía; olimpiada 84/84 sin MGT | Moderada que el MGT no aporta sin hueco; inferida que saltarlo ayude |
| C3 | **Principio de frontera** como idea central (paso 2) | Une en una sola idea FI-03, IS-03, IS-04 y las reglas 1 y 2 de v9: toda forma vale en el terreno donde se midió | Lab R3 P5 y P7 (jaula) frente a P1 (ventaja); Vulcano y paridad en Serie 1 | Moderada (código, 3 problemas); débil en Serie 1 |
| C4 | **Varias formas iniciales vivas** y acoplar partes | Un solo arranque es un supuesto del meta-modelo sin probar: desenfocarlo es FI-05; unir formas parciales es acoplar (TR-04) | Lab R2–R3: el equipo sin MGT ganó con muchos arranques y combinando soluciones | Inferida |
| C5 | **Ampliar la frontera de lo válido** como desenfoque temporal | Desenfocar la distinción válido/inválido y volver a enfocar al final: la misma operación que enfocar/desenfocar, aplicada al fin | Regla 3 de v9; Lab R3 P7 sin MGT | Inferida |
| C6 | **Tabla síntoma → componente** en el ciclo (paso 5) | Ubicar cada falla en su componente (criterio v3) aplicado a los intentos: cada intento es un eslabón de la cadena | Reglas 2–4 de v8; TD-03 | Moderada y mixta (Lab R2–R3) |
| C7 | **Suspender solo sin medición posible;** mientras queden intentos, no rendirse | Deriva de IS-05: rendirse es suspender sin plan de medición, la jaula de esa entrada | Regla 4 de v9; Lab R3: el MGT se rindió antes (unos 75 contra 96 intentos) | Hecho que se rindió antes; efecto de la regla sin probar |
| C8 | Al menos 3 candidatos desde **operaciones y componentes distintos**, sin plantilla | Variar la operación es variar la transformación; variar el componente evita que todos los candidatos compartan la misma jaula | TR-02; criterios v4–v6 | Moderada (Serie 2 R4: idea clave 5/4/1 contra 2/5/3) |
| C9 | Medir en el caso más pequeño **que comparta la barrera** | La medición en pequeño es un MGT; solo sirve si su isología con el caso real incluye la barrera | TR-09; juguete de v6; regla 1 de v8 | Débil (T18 de Diagnóstico) |
| C10 | **Procedimiento para reconciliar** (6 pasos, con tetralema del choque) | Hace operativa la definición de reconciliación del marco (forma C con isología parcial con A y con B, más predicción nueva) | Marco v0.5; FF-01, FF-02 | Inferida: ninguna prueba lo pidió |
| C11 | **Cierre con la correspondencia** (paso 7) | Una correspondencia entre soluciones es una isología horizontal entre dos MGT; sin escribirla no se puede transferir | Fin declarado por Dan: detectar patrones y correspondencias entre soluciones | Inferida: transferencia nunca medida |
| C12 | **Verificar el verificador** (paso 4) | La medición es un MGT con su propio hueco (IS-06) | Fallos de protocolo propios (títulos filtrados, condiciones desiguales, 41 contra 40) | Hechos de nuestras pruebas |
| C13 | **Tipos de tarea con su fin declarado** | FN-01: el fin dice qué distinciones conservar; resolver, reconciliar, diagnosticar y transferir piden fines distintos | Huecos 1, 2 y 4 de la Biblioteca v2 | Inferida |
| C14 | Biblioteca integrada **sin "visto en"**; evidencia fuera del texto del resolutor | Separar la abstracción de la evidencia (Dan, msg. 90) y no sesgar al resolutor hacia problemas ya vistos | Biblioteca v2 | Decisión de diseño |
| C15 | Reglas de v8 sobre persistir pasan a TD-03; "probar el programa primero" a TR-09 | Cada regla queda dentro de una operación de un componente, no como regla suelta | v8 | Moderada y mixta |

## Fusiones

| Antes | Ahora | Por qué |
| --- | --- | --- |
| FI-01 y FI-02 | FI-01 (desenfocar completo dentro de la misma entrada) | Son la misma operación; FI-02 es su condición de cierre |
| Reglas 1 y 2 de v9, FI-03, IS-03, IS-04 | Principio de frontera + las tres entradas | Una sola consideración en tres componentes |
| Criterio v3 (5 reglas) | Pasos 1, 2, 5 y 6 | El criterio v3 era el método para juzgar teorías; ahora es el mismo ciclo que para resolver |

## Lo que quedó fuera y por qué

| Qué | Por qué | Dónde sigue |
| --- | --- | --- |
| Formato rígido de v6 (balance con órdenes de magnitud, plantilla por tarea) | Como receta rígida no superó al resolutor (v4–v6; "Encuentra el lema" 41 contra 40). Se conserva el contenido: qué gana y qué paga cada candidato | criterio_v6.md |
| Técnicas concretas dentro de entradas (pasar de Python a C, simetría Z_k, penalizaciones específicas) | Son trucos de un problema; la forma general (sustituir la potencia, desenfocar la estructura, ampliar la frontera) sí entra | Biblioteca v2, "visto en" |
| Posiciones filosóficas, veredicto de novedad, ejes x y z, niveles físico/lógico/conceptual/mental | No cambian ningún paso del resolutor | MGT v0.5 Consolidado |
| Ejemplos históricos de Serie 1 | Sesgan al resolutor y son evidencia débil | Banco de casos |

**Ninguna entrada de la Biblioteca v2 resultó ser solo un truco.** Lo que quité fueron detalles de técnica dentro de entradas. TR-05 y TR-06 quedan marcadas como candidatas (un caso cada una).

## Qué tendría que pasar para revertir cada pieza

| Pieza | Se revierte si |
| --- | --- |
| C2 Paso 0 | El brazo con MGT resuelve menos o más lento los problemas fáciles que el control |
| C3 Frontera | En problemas donde la estructura sí cabe, el MGT la abandona más que el control |
| C4 Formas vivas | Gasta más intentos sin resolver más |
| C7 No rendirse | El MGT sigue rindiéndose antes que el control, o gasta los intentos sin mejorar |
| C10 Reconciliar | En tareas de reconciliación no supera al control en el error sobre la zona intermedia |
| C11 Correspondencia | En la prueba de transferencia no hay diferencia con el control que vio la solución sin abstraer |

# MGT: registro de cambios v0.6 → v0.7 (borrador)

Borrador en modelo/versiones/v0.7-borrador.md. MGT.md y el Doc no cambian hasta que Dan lo apruebe. Ningún cambio está probado todavía; la ronda E2 se diseñó para medir el 1, el 2 y el 3.

| # | Cambio | Dónde | Evidencia que lo motiva | Evidencia que falta |
| --- | --- | --- | --- | --- |
| V1 | Una reconciliación es una forma generativa, no un ajuste: A y B salen de C por dos transformaciones distintas, y C tiene menos grados de libertad que lo que explica. Verificar pide las tres cosas | Parte 1 "Reconciliación"; procedimiento, pasos 6 y 7; FF-01; correspondencia 7 | E1, problema P13: los tres brazos ajustaron una forma genérica a A y B juntas y no vieron el sesgo de 19 % de B (hallazgos F21). Problema P19: ningún resolutor buscó una forma generativa (F22). Moderada: dos problemas, un modelo | Que en E2 el brazo v0.7 tenga menor error en la zona intermedia que v0.6 y que el control en los problemas de reconciliación |
| V2 | Antes de unir, preguntar de quién es el desacuerdo (IS-06): fijar la forma de un lado sin ver el otro, predecir lo que mide el otro y leer el residuo, en las dos direcciones | Procedimiento, paso 2 nuevo; IS-06 amplía su "cuándo aplica" | A favor: en P13 IS-06 nunca se disparó y el sesgo de medición se absorbió en la forma (F21). En contra: en P19 la adenda de predicción cruzada sola no cambió el resultado (F22, 2 réplicas). Por eso V2 va junto con V1 y no sola. Débil | Que en E2 los problemas con sesgo o deriva de medición (E01, E02, E03, E08, E12) mejoren con v0.7 frente a v0.6; que la traza muestre la operación |
| V3 | Paso 0 con salida explícita: si no hay hueco, entregar y cerrar; un primer intento bueno no prueba que no haya hueco si la medición no ve el error | Paso 0 | E1: 16 de 18 problemas en techo; el brazo MGT gastó más envíos (1,36 contra 1,23) sin ganar q. Moderada | Que en E2 el brazo v0.7 no gaste más intentos que el control en los problemas donde el control ya resuelve |
| V4 | Limpieza: el texto ya no menciona pruebas ni ejemplos (regla de Dan) | Encabezado; "Cómo usar"; Parte 3, encabezado y TR-05, TR-06; correspondencia 5; Parte 4 entera; Reconciliación (Bohr) | Hallazgos D01–D04 | Ninguna: es una regla, no una hipótesis |
| V5 | Tetralema: "que no haya forma común también es una respuesta posible" | Procedimiento, paso 5 | Diseño de E2 (problema E25, donde la respuesta correcta es que no hay ley común). Sin evidencia aún | Que en E25 v0.7 no fuerce una forma común más que el control |

Detalles de V4: se quitaron "Aún no se ha probado", la mención de la Biblioteca v2 y del Registro de cambios, "(v4–v6)", "laboratorio R2 y R3", "(una ronda)" en la correspondencia 5 (ahora "un ciclo"), "Candidata: un caso" en TR-05 y TR-06, Bohr y la referencia al Consolidado v0.5. "Probado" pasó a "medido" donde hablaba de evidencia. Se quitó la referencia suelta a FI-02 (fusionada en FI-01 en la v0.6).

Se revierte: V1 si en E2 v0.7 no baja el error en la zona intermedia frente a v0.6; V2 si los resolutores v0.7 no hacen la predicción cruzada (según la traza) o la hacen sin efecto; V3 si v0.7 gasta más intentos que el control donde el control resuelve.

# MGT: registro de cambios v0.6 → v0.8

2026-12-15 · Dan. La v0.8 reescribe el MGT desde la formulación que Dan explicó esa mañana. El texto anterior está en versiones/v0.6.md. **El borrador v0.7 nunca se aprobó;** sus cambios V1 (forma generativa), V2 (de quién es el desacuerdo, dentro de IS-06), V3 (salida del paso 0), V4 (limpieza) y V5 (que no haya forma común) se incorporan aquí. Ningún cambio está probado.

## Por qué

E1, E2 y E3 usaron el MGT como una lista de pasos para reconciliar A y B, no como una cadena de MGT con transformador e isología en cada eslabón. Dan preguntó si eso atendía a la manera verdadera de formular el MGT; la respuesta es que no.

## Cambios

| # | Cambio | Dónde | Viene de | Evidencia |
| --- | --- | --- | --- | --- |
| W1 | **La unidad del MGT** con sus nueve componentes; el transformador es un papel, no un agente; la forma final resignifica a las iniciales | Parte 1, La unidad | Dan, llamada del 15 de diciembre | Definición |
| W2 | **Una igualdad es un MGT:** variables = formas iniciales, asignaciones = isologías iniciales, operador = transformador, aplicarlo = transformación, signo igual = isología final, variable nueva = forma final | Parte 1 | Dan (v = d/t, E = mc²) | Definición |
| W3 | **Cadena, anidamiento y escala;** una expresión es un árbol de MGT | Parte 1 | Dan | Definición; el anidamiento es TR-10 |
| W4 | **Isología** amplía su definición (igualdades, correspondencias, isomorfismos, directas o a través de una transformación) y el **rigor** sale de ella: es transversal | Parte 1 | Dan | Definición |
| W5 | **Igualar a cero, el cero compartido, llevar al extremo,** y la pregunta abierta sobre el infinito | Parte 1; TR-11, TR-12, IS-11 | Dan | Inferida; el infinito queda como hipótesis |
| W6 | **Reconciliar = un árbol C que contiene a A y a B,** cada una por su transformación, con menos grados de libertad que lo que explica | Parte 1 | Dan y V1 | Inferida (V1 sin efecto en E2) |
| W7 | **Describir y descubrir** | Parte 1 | Dan: pasar de describir ecuaciones a descubrirlas | Definición |
| W8 | **Método en 9 pasos centrado en construir y verificar el árbol;** el paso 6 verifica cada eslabón (unidades, sentido, frontera, igual con datos, extremos) | Parte 2 | Propuesta aceptada en la llamada | Inferida; E3 mostró que el MGT cambia el acto solo cuando actúa dentro del ciclo |
| W9 | **Tabla de bloqueo por eslabón** con tres filas nuevas (unidades, falla fuera de los datos, forma común) | Parte 2 | W8 | Inferida |
| W10 | **Operaciones nuevas:** IS-10 Verificar el eslabón, IS-11 Recuperar en los extremos, TR-10 Anidar o desanidar, TR-11 Llevar al extremo, TR-12 Igualar a cero; correspondencia 8 | Parte 3 | W2 a W5 | Inferida |
| W11 | Se quitan el procedimiento de reconciliar de 7 pasos y la tabla por tipo de tarea: los cubren Reconciliar (parte 1) y el método | Parte 2 | Elegancia (regla de Dan) | Decisión de diseño |
| W12 | Las lecturas de Dan (método científico, ingeniería, v = d/t, E = mc², el dato que viaja) van a consideraciones.md, no al MGT | consideraciones.md | Regla de Dan: el MGT no menciona ejemplos | Regla |

## Qué tendría que pasar para revertir

| Pieza | Se revierte si |
| --- | --- |
| W8 Árbol verificado | En E5, el brazo que construye y verifica el árbol no baja el error fuera de los datos frente al control con el mismo costo de revisión |
| W5 y W10 Extremos y cero | En los problemas de reconciliar de E5, el brazo MGT no recupera las formas conocidas en sus extremos más seguido que el control |
| W11 Sin procedimiento de 7 pasos | La reconciliación empeora frente a E2 y E3 en problemas comparables |

# MGT: revisión de la v0.8 contra la formulación de Dan (v0.8.1)

2026-12-15 · Dan. Cada afirmación de la llamada del 15 de diciembre se buscó en el texto del MGT. El texto anterior está en versiones/v0.8.md.

| Afirmación de Dan | Dónde está | Resultado |
| --- | --- | --- |
| La forma final de un paso es la inicial del siguiente; si cada isología se cumple, el foco viaja | Cadena, anidamiento y escala, 1 | Cumple |
| De lejos una transformación, al enfocar miles | Cadena, anidamiento y escala, 3 | Cumple |
| Isologías: igualdades, correspondencias, isomorfismos, directas o a través de una transformación | Isología y rigor | Cumple |
| El rigor no es isología: es transversal | Isología y rigor | Cumple |
| En v = d/t: foco = objeto; d y t formas iniciales interdependientes | Una igualdad es un MGT; La unidad | Cumple |
| Las asignaciones "d = …", "t = …" son las isologías iniciales | Una igualdad es un MGT | Cumple |
| El operador es el transformador; dividir es la transformación; no necesita agencia | La unidad; Una igualdad es un MGT | Cumple |
| El "=" es la isología final; la forma final resignifica las iniciales en una variable nueva | La unidad; Una igualdad es un MGT | Cumple |
| c² es forma final de otro MGT dentro de E = mc² | Anidamiento (árbol de MGT); TR-10 | Cumple, sin el ejemplo (regla de Dan) |
| Igualar a cero desenfoca; partir del cero enfoca; A = 0 = B reconcilia | Enfocar y desenfocar; TR-12 | Cumple |
| Cero e infinito, extremos de una misma no-dualidad; ¿tender a infinito reconcilia? | Enfocar y desenfocar, pregunta abierta | Cumple como hipótesis. **Ajuste R1** |
| Pasar de describir ecuaciones a descubrirlas | Describir y descubrir | Cumple |

## Cambio

| # | Cambio | Dónde | Por qué | Se revierte si |
| --- | --- | --- | --- | --- |
| R1 | Se distinguen los dos ceros: igualar a cero actúa sobre la igualdad entera; llevar a cero, sobre una forma dentro de ella | Parte 1, Enfocar y desenfocar | La v0.8 usaba "cero" en los dos sentidos, y la pregunta de Dan sobre el infinito pide saber cuál de los dos tiene su análogo en el infinito | Dan aclara que para él son un solo acto |

Las preguntas que abre la revisión están en preguntas.md.

## 2026-12-15 · glosario y respuestas de Dan (sin cambio en MGT.md)

- **glosario.md (nuevo):** cada componente con la pregunta que responde según Dan, y 15 operaciones (enfocar, desenfocar, agregar, desagregar, encapsular, disolver, igualar a cero, llevar a cero, llevar a infinito, completar con el extremo, definir, describir, descubrir, resolver, reconciliar) con qué hacen, el hueco que llenan y sus palabras asociadas. Las ideas de Dan van como hipótesis.
- **preguntas.md:** respuestas de Dan a Q1–Q6; Q2 respondida (R1 se mantiene); Q7 nueva (dualidades).
- **Pendiente:** la tabla de la Parte 1 de MGT.md usa preguntas más cortas que las de Dan; se alinean si Dan lo aprueba.

# MGT: v0.8.1 → v0.8.2

- **Preguntas por componente (Dan):** la tabla de la Parte 1 guarda todas, las cortas y las de Dan, porque son formas distintas de preguntar lo mismo. Se añade una frase que lo dice.
- **El fondo (Dan):** queda fuera de la tabla porque no tiene forma; una frase junto a la tabla dice que está detrás de todo componente. Que sea lo más importante del modelo se marca como hipótesis de Dan.
- **Reversión:** si Dan prefiere una sola pregunta por componente, se vuelve a versiones/v0.8.1.md.
- glosario.md se alinea con la tabla.

# MGT: v0.8.2 → v0.9

2026-12-15 · Dan. El texto anterior está en versiones/v0.8.2.md.

| # | Cambio | Dónde | Por qué | Se revierte si |
| --- | --- | --- | --- | --- |
| N1 | Los componentes forman una línea del fondo al fondo: fondo · foco · forma inicial · transformación · forma final · fin · fondo; foco y fin se difuminan de o hacia el fondo | Parte 1, Los niveles (nueva) | Imagen de Dan: "Al centro el fondo. El primer nivel el foco, el segundo la forma inicial, el siguiente transformación, el siguiente forma final y el último el fin" | Dan prefiere los círculos concéntricos u otra figura |
| N2 | Las isologías son las fronteras entre niveles | Parte 1, Los niveles | Dan: "Las isologías serían las líneas separadoras entre niveles" | Una isología que no sea frontera entre dos niveles |
| N3 | Conformar (foco → forma inicial) y deformar (de vuelta) nombran los dos sentidos de la isología inicial | Tabla de la unidad, Isologías iniciales | Términos de Dan. La isología inicial ya ligaba la forma inicial con el foco, así que conformar y deformar le dan nombre a esa frontera y no crean una isología aparte | Dan quería una isología distinta de la inicial |
| N4 | Isología de fin, nueva: afinar (forma final → fin) y definir (de vuelta). Solo existe si hay fin | Tabla de la unidad, fila nueva | Términos de Dan: definir "para que sea la misma terminología"; afinar, de *ad finem*, hacia el fin, y ajustar hasta que quede justo ("Afinar me gusta"). Descartó destinar y confinar, que va en la misma dirección que definir. El nombre "isología de fin" es provisional | Dan propone otro nombre o la frontera no se puede medir |

**Pregunta abierta, sin decidir:** dónde va el transformador en la línea, y si la frontera entre forma inicial y transformación es otra isología (preguntas.md, Q8).

# MGT: v0.9 → v0.10

2026-12-15 · Dan. El texto anterior está en versiones/v0.9.md.

| # | Cambio | Dónde | Por qué | Se revierte si |
| --- | --- | --- | --- | --- |
| L1 | La línea de niveles sale del fondo y vuelve a él, y cada frontera tiene un verbo de ida y uno de vuelta: enfocar/desenfocar (fondo ↔ foco), conformar/deformar (foco ↔ forma inicial), transformar/reformar (forma inicial ↔ transformación ↔ forma final), refinar/confinar (forma final ↔ fin), finalizar/definir (fin ↔ fondo) | Parte 1, Los niveles; tabla de la unidad | Propuesta de Dan (1:12 PM) y "Transformar y reformar o reformular". Reemplaza afinar/definir de la v0.9: definir pasa a la frontera fin ↔ fondo y confinar a la de forma final ↔ fin | Dan cambia algún verbo |
| L2 | Toda transformación conserva o pierde información; reversible es la que se reforma sin pérdida | Parte 1, Información (nueva) | Dan: "Hay transformaciones en las que se pierde información?" | Una transformación que no se pueda clasificar así |
| L3 | Hipótesis de Dan: lo perdido vuelve al fondo; las formas perdidas o no descubiertas podrían reconciliar a otras; si se detecta cómo se pierden, se podría saber cómo recuperarlas | Parte 1, Información, marcada como hipótesis | Palabras de Dan | Dan la retira, o una prueba la refuta |

Fuera de MGT.md: catálogo de pérdidas y recuperaciones (PR-1 a PR-8), la consideración IN-01 y cinco casos históricos candidatos, en consideraciones.md; Q9 en preguntas.md. Reformular queda como sinónimo de reformar, y resolver como sinónimo de finalizar, en el glosario.

# MGT: v0.10 → v0.11

2026-12-16 · Dan. El texto anterior está en versiones/v0.10.md. Dan dijo sí a los tres cambios y agregó "no solo a cuántas, yo me imagino también que a cuáles… Sino se perdería información".

| # | Cambio | Dónde | Por qué | Se revierte si |
| --- | --- | --- | --- | --- |
| A1 | Toda isología declara su alcance: todas, algunas (y cuáles) o las de un terreno | Parte 1, Isología y rigor | Q12; la lógica tiene la forma (∀, ∃, ∀ en un terreno) | Una isología que no se pueda declarar así |
| A2 | Se guarda el camino de cada transformación; tender no es llegar | Parte 1, Información | Q14; en el cálculo el límite depende del camino | Dan prefiere tratar el camino como forma aparte |
| A3 | De cada pérdida se registra cuánto y cuáles formas iniciales dan la misma final | Parte 1, Información | Q15 y el agregado de Dan: "también a cuáles" | El registro de cuáles resulta imposible en un caso que importe |
| A4 | Tres maneras de recuperar: invertir, guardar antes, elegir entre candidatas con información de fuera | Parte 1, Información | Consecuencia de A2 y A3; venía de consideraciones.md (PR-9 a PR-13) | Dan prefiere dejarlo en consideraciones.md |
| A5 | El paso 6 del método verifica alcance y pérdida en cada nodo | Parte 2, paso 6 | Para que A1 y A3 se usen | Junto con A1 o A3 |

Fuera de MGT.md: Q12, Q14 y Q15 pasan a respondidas en preguntas.md. Q19 (isologías de un solo sentido) sigue abierta.

## Checkpoint (16 dic, 9:52 PM)

Pedido por Dan. Estado de la representación (hiperesfera y Esferas):

- **Qué tenemos:** focos sin atributos; la forma (signo, magnitud, sentido, dirección, significado) se le atribuye al foco. Hiperesfera = cuaterniones unitarios (cubierta doble). Esferas: acercamiento 4D a una esfera de la hiperesfera, con vista 3D que pierde la vuelta (se recupera con el conteo de inversiones). Operadores ≠, =, / entre filas; = y ≠ en dos niveles (signo y atributos), verde, ámbar, rojo; el = da huella a un 0 sin huella.
- **Qué ya existía en matemáticas:** cuaterniones y cubierta doble (espinores), fibración de Hopf hacia la esfera de Riemann, cero con signo por convención (IEEE), sumas no conmutativas de ordinales.
- **Qué podría ser hueco:** aritmética exacta de 0 e ∞ con dirección y huella, más allá de convención; regla de igualdad en dos niveles (signo y atributos). Sin verificar.
- **Qué falta:** probar que lo hecho en 4D baja a la esfera de Riemann (o por qué no); i en las divisiones; operadores con foco y forma; pruebas de descubrimiento.

- **18 dic, intención de Dan:** la siguiente prueba relacionará la forma del cero semiótico con el primer 0 del cuaternión cero (va aquí y no en MGT.md, que no menciona pruebas).

## 2026-12-18 · pruebas actuales

- Dan: E1–E6 y las pruebas anteriores quedan como legado. Las pruebas actuales son Foco, Flujo y Forma. De ellas, Foco es la que se ha probado bien; Flujo está en curso y Forma sigue.
- En el select, Flujo pasa del ícono de línea punteada al de línea.
- En un espacio 0D no hay nada más que enfocar que el foco: la fila del espacio deja de mostrar Enfocar. En 1D y en las demás dimensiones el botón se queda.
- La Hiperesfera se sirve con live-server en el puerto 8000, para que el navegador recargue al guardar.

## 2026-12-18 · Flujo: punto, dos puntos, curva

- Dan: quitar el campo del punto; todavía no llegamos a la letra. El punto conformado ya no muestra campo ni Enfocar.
- En el Flujo se puede enfocar otro punto. Quedan dos puntos sobre el flujo.
- Con esos dos puntos, elegir Curva la pone entre ellos: los dos puntos pasan a ser sus extremos y la curva se ve, con o sin wireframe.
- Hipótesis 51 en `modelo/MGT.md`, con las palabras de Dan.

## 2026-12-18 · el foco bajo el punto

- Dan: el foco del punto no es un asunto de pintarlo; hay que hacerlo explícito en la indentación. Bajo un punto solo puede haber un foco.
- Al conformar un punto se ve, indentado, su Foco: borde punteado, sin conformar ni deformar, sin Enfocar. Si se desenfoca, el punto puede volver a enfocar ese único foco.
- Hipótesis 52 en `modelo/MGT.md`, con las palabras de Dan.
- Dan: "lo entendiste perfecto". La lectura del foco anidado queda confirmada; la hipótesis 52 sigue sin darse por buena.

## 2026-12-18 · fondo en Agregada, estado al recargar, prueba Faz

- Dan: en Agregada las formas perdieron su fondo; lo notó en el Punto. La forma que no está dentro de otra forma con fondo lleva la capa de luz de más afuera. El espacio no cuenta como esa forma, porque no tiene fondo.
- Dan: conservar el estado para que un reload deje el trabajo como estaba. El sandbox guarda la prueba, el espacio, las formas, lo conformado, la vista y la cámara, y al recargar los vuelve a poner.
- Dan: la tercera prueba no se llama Forma; se llama Faz (2D). La prueba queda como el espacio Faz, sin formas dentro, para verla.
- Hipótesis 53 en `modelo/MGT.md`, con las palabras de Dan. La 49 queda corregida en el orden de las pruebas.

## 2026-12-18 · ícono, puntos y faz infinita

- Dan: el ícono de la prueba estaba bien. Faz vuelve al ícono de forma que tenía.
- Dan: los puntos del wireframe del flujo estaban muy juntos y los de la faz muy separados. Flujo y Faz quedan con la misma separación.
- Dan: la faz debe ser infinita como el flujo; parecía que se cortaba. El plano llega al borde de la vista, y de canto se ve como su recta, también de borde a borde.
- Esto sostiene la hip. 53 y la 50: la Faz es un espacio, sin borde, como el Flujo. No se dan por buenas.

## 2026-12-18 · ejes, select, Volumen e Hipervolumen

- Dan: en el Flujo, el click drag solo mueve la cámara en el eje del flujo. En la Faz, en los dos ejes del plano. Arrastrar ya no gira esas dos: corre la vista sobre la recta o sobre el plano.
- Dan: en el select, ícono y palabra, como en la lista. El botón de la prueba muestra los dos.
- Dan: después de Faz, una prueba 3D con ícono de cubo, llamada Volumen, y otra 4D con ícono de hexagon-3d, llamada Hipervolumen. Las dos empiezan con ese espacio, sin formas.
- El mensaje de Dan siguió con "Y vamos a" y se cortó.
- Hipótesis 54 y 55 en `modelo/MGT.md`, con las palabras de Dan. No se dan por buenas.

## 2026-12-18 · el dibujo llena la ventana

- Dan: al contenido principal no le debería afectar el padding de la ventana; debería llenar el espacio. La retícula del espacio llega al borde de la ventana. El margen se queda en la interfaz.
- En el Flujo, arrastrar a lo largo de la recta corre el punto; arrastrar de través no lo mueve. La frase "Y vamos a" sigue cortada.

## 2026-12-18 · puntos del wireframe

- Dan: los puntos del wireframe deben tener el mismo tamaño en todas las dimensiones, y aguantan más separación. En Foco, Flujo, Faz, Volumen e Hipervolumen los puntos del espacio quedan del mismo radio. En el Flujo y en la Faz la separación pasa de 18 a 32 píxeles.

## 2026-12-18 · Volumen e Hipervolumen como espacios

- Dan: de las metaformas, Volumen es un espacio, y Esfera y Cubo se desindentan. Igual con Hipervolumen: Hiperesfera e Hipercubo se desindentan.
- Las dos metaformas quedan punteadas y sin fondo, como Foco, Flujo y Faz. Soltarlas enfoca el espacio en 3D o en 4D. El select de una forma ya no las ofrece.
- Esto corrige el árbol de las hip. 15, 17 y 26: esos nombres dejan de ser la forma de la que se hereda. Hipótesis 56 en `modelo/MGT.md`, con las palabras de Dan. No se da por buena.

## 2026-12-18 · blur y select al enfocar

- Dan: aunque algunas filas no tengan fondo por luminosidad, que sí tengan blur para diferenciarse del wireframe. Las filas sin forma difuminan los puntos de atrás; sin el blur, esos puntos se ven nítidos.
- Dan: al enfocar algo nuevo, que aparezca solo el select de su metaforma. Al enfocar una forma sin elegir, el menú se abre.

## 2026-12-18 · la transición entre pruebas

- Dan: la transición entre pruebas sigue sin ser fluida. El dibujo del espacio pasaba de una dimensión a otra en un cuadro, y la lista de metaformas se deshacía y se volvía a armar aunque fuera la misma.
- El espacio llega a su dimensión y a si está enfocado en el mismo tiempo que los demás cambios. Si cambia la dimensión y el espacio se sigue viendo, la retícula de antes se va y la nueva entra a la vez. Vale al elegir otra prueba, al cambiar la dimensión y al soltar un espacio.
- Si las metaformas ya son las de inicio, la lista se queda. Solo vuelve lo que en ellas cambió. Al recargar, el espacio empieza ya en su estado.

## 2026-12-18 · alto de la forma deformada

- Dan: una forma deformada en el panel tiene el mismo alto que sus botones. El primer cambio igualó también el alto de las conformadas, y el margen de arriba y de abajo de sus botones quedó en 0.
- Dan: «1. No sé que hiciste pero no quedó bien. Los paddings conformados o enfocados están mal». Una forma deformada sigue midiendo lo que sus botones. Una conformada o enfocada vuelve a llevar el margen de antes alrededor de ellos. Esto queda como corrección vista, no como regla aceptada.

## 2026-12-18 · margen fluido, arrastre, giro de la Faz y puntos desde el centro

- Dan: «Mejor, pero como que brinca. No está fluido.» El margen de la conformada o enfocada entra y sale en el mismo tiempo que los demás cambios, en Desagregada, Agregada y Unificada. Deformada, la fila sigue midiendo lo que sus botones.
- Dan: «Cuándo hago click drag se siente como que el movimiento de las formas y el espacio está desfasada.» Los puntos del wireframe salen del centro y se corren con las formas. Al arrastrar, la forma se queda sobre su punto.
- Dan: «en faz la rotación no es 2D sino 3D.» En la Faz, girar mueve el plano sobre sí mismo. Los puntos siguen a la misma distancia del centro.
- Dan: «que todos los puntito del wireframe se pinten a partir del puntito del centro para que lo que vayamos agregando coincida con los puntitos del wireframe.» Hay un punto en el centro, y las unidades se cuentan desde él. Lo que se agrega en el Flujo y en la Faz cae sobre esos puntos.
- Hipótesis 57, 58 y 59 en `modelo/MGT.md`, con las palabras de Dan. No se dan por buenas. Lo visto sostiene también la hip. 21.

## 2026-12-18 · el scroll del panel de formas

- Dan: "Also, el panel trae un scroll que no necesita. Solo si las formas exceden el espacio disponible que salga un scroll, no?"
- Las dos hojas del panel ocupaban el mismo lugar, y la de metaformas, aunque oculta, seguía midiendo el alto. En Formas, con pocas formas, el panel tomaba el alto de esa lista y, si no cabía en la ventana, salía un scroll.
- El panel mide la hoja que se ve. El scroll sale solo cuando esas formas no caben. Si caben, no hay scroll ni hueco de barra.

## 2026-12-18 · la curva entre dos puntos

- Dan: "Si pongo una curva entre dos puntos por qué no se está trazando la curva?"
- Con dos puntos en el Flujo, elegir Curva en el panel sí la ponía entre ellos: los dos puntos pasaban a ser sus extremos y el trazo se veía, con o sin wireframe. Los extremos seguían sobre los puntos del wireframe.
- Soltar Curva desde las metaformas, con esos dos puntos ya en el Flujo, dejaba la Curva vacía al lado de los dos puntos. En el panel estaba la Curva; en el dibujo seguían los dos puntos, sin trazo, con o sin wireframe. El trazo sale de los extremos de la curva, y esa curva no tenía extremos.
- La misma regla vale al elegirla y al soltarla: una Curva nueva, con dos puntos ya en el espacio, queda entre esos dos puntos. Al soltarla, los dos puntos pasan a ser sus extremos y el trazo se ve, con o sin wireframe. Los extremos siguen sobre los puntos del wireframe.
- Lo visto se anota en la hipótesis 51, sin darla por buena.

## 2026-12-18 · nivel de detalle, Centrar y soltar una forma sobre otra

- Dan: "Que los wireframes tengan LOD y que si me acerco se fundan entrada más puntitos o si me alejo se fundan salida puntitos". Al acercar, los puntos de en medio entran fundidos. Al alejar, se van fundidos y la separación vuelve a leerse. Los que se quedan siguen desde el centro. Un punto que se agrega cae sobre un punto del wireframe. No queda un punto pintado con opacidad nula.
- Dan: "Que el botón de centrar si centre bien el contenido". Centrar mide lo que se dibuja, en la cámara y el zoom a los que va a llegar. El margen de las letras y el radio de un punto sin letra se quedan en píxeles, así que medir a otro zoom y agrandar corría el centro. Las letras cuentan por su caja, no por un círculo de su diagonal. Si el wireframe no se ve, las esferas no entran en esa medida.
- Dan: "Por qué si la cámara rota y le pico centrar no centra?" Con la cámara girada, Centrar medía en la cámara de llegada, pero el centro medido no coincidía con lo dibujado, y al agrandar el error crecía. Con la misma regla, después de girar, lo dibujado queda en el centro.
- Dan: "Y checa que eso funcione bien modificando todos los controles. Orientación, Disposición, etc." Después de cambiar Orientación, Disposición, Rotar o Wireframe, y de Centrar, lo dibujado queda en el centro, en el Flujo, en la Faz y en el cero semiótico.
- Dan: "Si pongo una forma sobre otra, podría conformarla?" No se cambió el comportamiento. Si lo que hay bajo el puntero puede recibir esa forma, al soltarla se conforman ese nodo y los de afuera, y la forma entra como lo que ese nodo recibe. Una curva recibe un punto: soltar un Punto sobre un punto de una curva deformada conformó la curva y le agregó el punto. Un punto solo recibe si todavía le falta su Foco; entonces el suelte conforma y enfoca el Foco, y no guarda la forma soltada como ese Foco. Si no puede recibirla, el suelte no entra en ella: si cabe en el espacio, se crea ahí. Una Superficie no cabe en el Flujo. En el cero semiótico, soltar un Punto sobre el Signo conformó el Signo y apareció un Punto adentro.
- Hipótesis 60 y 61 en `modelo/MGT.md`, con las palabras de Dan. No se dan por buenas. Lo visto sostiene también la hip. 59.

## 2026-12-18 · revisión de botones e interacciones de las pruebas actuales

- Dan: "Y revisa que cada botón, interacción, etc. funcione como debería". Se recorrieron, con clics, Foco, Flujo, Faz, Volumen e Hipervolumen: select de prueba, pestañas, las tres vistas, Enfocar, Desenfocar, Conformar, Deformar, select de metaforma, campo Nombre, Wireframe, Disposición, Orientación, Rotar, Centrar, arrastre, rueda, recarga y scroll del panel.
- El select de prueba, las pestañas y las tres vistas hicieron lo pedido. La misma prueba deja el estado; otra carga esa prueba. En 0D el espacio no tiene Enfocar. En 1D y arriba, Enfocar abre el select de lo que cabe. Conformar y Deformar cambian la fila. El espacio se desenfoca y, al soltar su metaforma, vuelve. Wireframe, Disposición, Orientación y Rotar responden. En el Flujo el arrastre se queda en el eje; en la Faz, en los dos del plano. La rueda acerca y aleja. Si las formas caben, el panel no tiene scroll; si no caben, sí.
- Al soltar un Punto, o al conformarlo, no aparecía su Foco: la revisión trataba ese Foco como una forma sin forma del espacio y lo desenfocaba, y el suelte no lo creaba. La regla queda general: una metaforma sin forma no cabe como forma del espacio; el Foco bajo un punto es el foco de ese punto. Un Punto soltado nace igual que uno enfocado, con su Foco. Si ese Foco se desenfoca, Enfocar vuelve a poner el mismo, no un segundo. El punto sigue sin campo de letra.
- Al recargar con el wireframe apagado, el botón podía quedar marcado como encendido aunque el dibujo no lo mostrara. Al restaurar, el botón queda en el mismo estado que el dibujo, igual que Rotar.
- No se tocó el nivel de detalle del wireframe, Centrar, el scroll ya corregido ni el trazo de la curva. En esta pasada la curva entre dos puntos del Flujo se veía, y Centrar, después de correr la vista, dejó el medio de esa curva en el centro. En la Faz, con Rotar encendido, la retícula se movió y el Punto soltado se quedó en el mismo lugar de la pantalla: eso queda para el trabajo de Centrar y Rotar. Al acercar, el Flujo dejó de leerse a 32 píxeles y en Volumen cambió el número de puntos: eso queda para el trabajo del nivel de detalle.
- No se anotó hipótesis nueva.

## 2026-12-18 · Canvas, campo de dimensiones

- Dan: "Agrega otra pestaña a la izquierda del Sandbox llamada Canvas donde podamos explorar." Y después: "Que el select de Canvas sea mejor un campo con una palabra al lado como X Dimensiones y uno pueda poner enteros no negativos".
- Quedó la pestaña Canvas a la izquierda de Sandbox. Debajo, un campo numérico con la palabra Dimensiones, en la forma "X Dimensiones". Solo toma enteros no negativos: 0, 1, 2… sin tope en 4. Un negativo, un no entero o un campo vacío vuelven al valor que había.
- En Canvas se pueden soltar metaformas o formas de distintas dimensiones. Al cambiar la dimensión, Punto, Curva, Signo e Hiperesfera se quedaron; solo cambió la representación. Sandbox sigue con su select de pruebas.
- Representación, sin regla nueva: el espacio se pinta con `reticula` de su dimensión; cada forma, con el dibujo de la suya. De 0 a 4 eso ya existía. Si la dimensión es mayor que 4, no hay dibujo propio: la retícula del espacio cae en la rama de 4D, y el espacio se nombra nD. Una forma de más de 4D no tiene dibujo en `porDim`. El select del espacio, en el panel, sigue ofreciendo solo Foco a Hipervolumen. Esto queda para que Dan lo confirme. No se anotó en `modelo/MGT.md`.
- No se tomó como regla de Canvas el trazo de la curva entre dos puntos. Ese cambio lo lleva otro trabajo.
- No se anotó hipótesis nueva.

## 2026-12-18 · Canvas, el campo de dimensiones abraza el número

- Dan: "Que el campo de dimensiones haga hugging para que se vea mejor".
- El campo ya no mide un ancho fijo. El ancho sigue al número: 0 y 6 quedan juntos, 12 se ensancha, y la palabra Dimensiones sigue al lado. La regla no cambió: enteros no negativos, y un valor inválido vuelve al anterior. Sandbox no muestra este campo.

## 2026-12-18 · la curva tiene sus dos puntos

- Dan: "Mejor que la curva no se trace entre dos puntos, sino que la curva tenga, en sí misma dos puntos".
- Antes, con dos puntos en el Flujo, elegir o soltar Curva tomaba esos dos puntos como extremos: salían del espacio, pasaban a la curva y el trazo unía esos mismos puntos. Sin puntos previos, la Curva quedaba vacía y sin trazo.
- Ahora una Curva nace con sus propios dos puntos y el trazo de esa curva. Los puntos que ya estaban en el espacio siguen ahí: la curva no se los apropia ni se traza entre ellos. Vale al elegirla y al soltarla. Cada punto de la curva nace con la misma estructura que un punto: su Foco. No se pidió otra regla de foco.
- En el Flujo, con dos puntos puestos, al agregar Curva los dos puntos siguieron, y la curva apareció con sus dos puntos y su trazo. Sin puntos previos, la curva también trajo sus dos puntos y su trazo. Al recargar se conservó. En la Faz, elegir Curva dejó la misma curva con sus dos puntos. En Cero Semiótico la curva de "Cero" siguió con sus puntos de letra.
- No se anotó hipótesis nueva.

## 2026-12-18 · Canvas, la forma no conserva su topología solo por quedarse

- Dan: "Pero que se puedan agregar formas de diferentes dimensiones no significa que van a conservar su topología. Un objeto de mayor dimensión se va a proyectar, mientras que uno de menor si se puede quedar como es".
- En Canvas se pueden agregar formas o metaformas de distintas dimensiones, y cambiar la dimensión del espacio no las quita. Quedarse no significa conservar la topología. Si la forma tiene menos dimensiones que el espacio, puede quedarse como es. Si tiene las mismas, se representa en su dimensión. Si tiene más, se proyecta.
- La proyección que el dibujo ya tenía es `ve4`, la cámara 4D: de 4D a 3D, un punto `(p, w)` se ve en `p·DW/(DW−w)`. Una forma de 4D ya se dibuja así. No se inventó otra proyección. El paso a pantalla, `scr`, es el de toda forma, también cuando la dimensión coincide.
- No hay proyección definida de una forma a un espacio de 0D, 1D o 2D, ni de una forma de 3D, 2D o 1D a un espacio de menos dimensiones, ni cuando la forma o el espacio pasan de 4D. Esos pares se dejaron con el dibujo de ahora.
- Visto: el Punto se quedó como punto en 0D y en 4D. La Curva se quedó como curva, con sus dos puntos, en 4D, en 3D y en 0D. La Esfera se quedó como esfera en 4D y en 3D. Al bajar y subir la dimensión, Punto, Curva, Esfera e Hiperesfera siguieron en el panel, y la retícula del espacio cambió. La Esfera en 2D, en 1D y en 0D siguió viéndose como esfera, y la Curva en 0D siguió viéndose como curva: no hay proyección definida para esos pares. La Hiperesfera vacía no se dibujó, así que no se vio la proyección de una forma de 4D; la retícula de 4D sí se ve con `ve4`.
- El campo de dimensiones abraza el número: 0 y 6 miden igual, 12 se ensancha, y la palabra Dimensiones sigue al lado. Sandbox no cambió: sigue con su select, y Cero Semiótico siguió dibujando el Signo.
- Quedó anotado en la hipótesis 8, como lo que Dan dijo. No se da por buena.

## 2026-12-18 · padding y gaps de la interfaz

- Dan: "Revisa bien el padding de los botones, los tab bars, los gaps, etc. Que todo sea consistente y se vea bien".
- Los botones, las pestañas y el select usan el mismo alto (`--h`), el mismo hueco (`--gap`) y el mismo margen a los lados. El campo de Dimensiones es un panel: el mismo padding y el mismo gap que las barras de pestañas. El menú usa ese gap. Una forma deformada sigue midiendo lo que sus botones; conformada o enfocada conserva el padding de antes, y ese padding sigue entrando y saliendo con los demás cambios.
- El campo de Dimensiones sigue abrazando el número. El dibujo sigue llenando la ventana.

## 2026-12-18 · Centrar en el hueco visible, con aire

- Dan: "Que a pesar de que el canvas ocupe toda la ventana, que el centrado si tome en cuenta lo que tiene alrededor para no encimarse". El canvas sigue llenando la ventana. Centrar mide el rectángulo más grande que no entra en el panel, las formas que se ven, las barras, el select y los botones, y deja el centro de lo dibujado en el centro de ese hueco.
- Dan: "Que el contenido no quede al ras del límite de la ventana al centrar. Que tenga algo de aire alrededor de botones y límites de la pantalla". El mismo aire, 16 píxeles, queda entre el contenido y la interfaz, y entre el contenido y los bordes de la ventana. No se cambió el padding de los controles.
- Antes de ese aire, en Cero Semiótico el hueco llegaba al borde de abajo de la ventana. Después, en la Faz con vista isométrica, el contenido quedó a 17,1 del borde de abajo y a 17,1 del select. En Cero Semiótico el menor aire a la ventana fue 56,2. En ningún caso el contenido quedó debajo del panel ni de los botones. El canvas midió 1920×1080.
- Después de correr la vista y de Centrar, el centro de los puntos de la Faz volvió al centro del hueco. Con Rotar, los puntos fuera del origen se movieron y siguieron sobre la retícula; el del origen se quedó, porque el origen no se corre. Un punto solo en el origen se queda en el mismo lugar de la pantalla al rotar, y la retícula gira a su alrededor.
- En el Flujo, después de Centrar, había 65 puntos de retícula, ninguno con opacidad nula; la separación mediana fue 30,46. No se volvió a medir el Flujo a zoom 1.
- Hipótesis 62 y 63 en `modelo/MGT.md`, con las palabras de Dan. No se dan por buenas. Lo visto de la 61 se actualizó: el centro es el del hueco, no el de la ventana.

## 2026-12-18 · Hover y click de una forma, en el panel y en el dibujo

- Dan: "si hago hover sobre alguna forma en la representación, que sea como hacer hover en el panel. Si hago click, que sea como conformarla o deformarla. Que la interacción en el panel tenga una correspondencia con la representación, y viceversa".
- En el panel, pasar encima de una forma deformada sube su luz de 14 % a 20 %. Tocar su fondo la conforma. Conformada, tocar el fondo no la deforma: la deforma su botón. El Foco no se conforma ni se deforma.
- Pasar encima de una forma del dibujo hace lo mismo que pasar encima de su fila, y al revés: la fila toma esa luz y la forma se resalta. Tocarla en el dibujo la conforma o la deforma, y el panel queda en el mismo estado. Tocar el vacío no hace nada. Una forma que no se dibuja no inventa un resalte. El toque es el de la forma dibujada, no el de una copia.
- Visto: en el Flujo, el Punto. En la Faz, el Punto y la Curva; el click en el trazo conformó y deformó la Curva, y el punto que ya estaba siguió. En Canvas, la Esfera en 4D y en 3D; la Hiperesfera vacía no se dibujó y su hover en el panel no inventó dibujo. No se cambió arrastrar la cámara, la rueda, Centrar, ni que la Curva nazca con sus dos puntos.

## 2026-12-19 · el panel de formas no se corta

- `#hojas` y la hoja que se ve podían encogerse bajo su contenido (`min-height: 0` y `overflow: clip`). La hoja oculta, fuera del flujo, seguía midiendo su alto y `#hojas` la recortaba. El panel quedaba en un renglón o dejaba fuera el último.
- `#hojas` y la hoja que se ve no bajan de su contenido. La oculta no pasa del alto de `#hojas`. Si las formas caben, se ven; si no, el panel se recorre.

## 2026-12-19 · la metaforma arrastrada sigue en su lista

- Dan: "que si arrastramos metaformas no desaparezcan de la lista de metaformas".
- Al arrastrar, la fila deja un hueco y una copia sigue al puntero. Al soltarla en el dibujo nace la forma y el panel pasa a Formas. La metaforma no se marca ida ni sale de DC: sigue en la lista y puede arrastrarse otra vez.
- Visto: en Sandbox Flujo, Punto dos veces y Flujo. En Canvas, Esfera dos veces y Punto dos veces. Tras recargar, las 19 siguen. El panel no se cortó: `#hojas` y la hoja visible siguen en `min-height: min-content`; la oculta, `max-height: 100%`. No se cambió el artefacto.

## 2026-12-19 · el panel no deja un botón cortado abajo

- Dan: "Y el panel se sigue cortando abajo". En Metaformas, con la ventana más baja que la lista, el borde del panel cortaba el siguiente botón. No era la ventana: quedaban 10 px de margen. `#hojas` y la hoja medían el contenido; `#esp` lo recortaba.
- Si el alto disponible corta un control, el panel termina donde empieza ese control. El scroll lo deja ver entero. Si todo cabe, no hay scroll. En 1280×700, MGT quedó entero y Enfoque fuera; al recorrer, el + se vio entero. En 1512×900 la lista cupo y el + quedó entero, sin scroll. Formas y Canvas igual.

## 2026-12-19 · luminosidad de los fondos

- Dan: "aumenta un poquitito la luminosidad de los fondos que casi no se distinguen. El fondo fondo que representa lo que no podemos nombrar que sí sea negro. Todo lo demás, como no es el fondo, que si tenga aunque sea un poquitito de luminosidad. Para los que ahorita tienen un borde punteado por ejemplo que su luminosidad sea mínima".
- Una sola escala, el mismo tono: ventana 0 %; lo punteado, luz mínima 5 %; campo 8 %; panel 14 % al 70 %. Las formas siguen en 18 % y los botones en 10 %. El panel era 11 % al 60 % sobre un fondo de 7 %; el campo era ese mismo 7 %.
- Visto: en Sandbox y en Canvas el fondo de la ventana quedó negro. Flujo, Foco, Faz y las demás filas punteadas se ven apenas. El panel, las filas con forma, los botones y el select se distinguen. El campo de la Esfera, en Canvas, ya no es el negro de la ventana.

## 2026-12-19 · el padding horizontal iguala al vertical

- Dan: "Me gusta que en los botones el padding horizontal es consistente con el vertical, pero me gustaría aún más que eso fuera consistente para todos los componentes."
- La referencia son los botones de solo ícono: 7 px a cada lado, el hueco que deja un ícono de 16 px en un alto de 30. El padding a los lados queda igual al de arriba y abajo. Los botones con ícono pasan de 12 a 7. El select de prueba y los botones de solo texto, de 12 a 7,2, el hueco de su renglón. El campo de Dimensiones, de 8 a 7,2. El menú, de 12 a 4. Una forma deformada sigue midiendo 30 y su padding queda en 0; conformada o enfocada conserva 4. Las filas del panel pasan a 4 por los cuatro lados, y el padding sigue entrando y saliendo al conformar y deformar.
- Visto: en Sandbox y en Canvas, pestañas 7 y 7, select 7,2 y 7,2, Dimensiones 7,2 y 7,2, menú 4 y 4. El último control del panel de Metaformas en Flujo y de Formas en Canvas quedó entero.

## 2026-12-19 · la interfaz sigue la letra del navegador

- Dan: la interfaz debe ser consistente con la letra del navegador. Rem, no px fijos. Con la letra en 16 px, 8 px es 0,5 rem y 16 px es 1 rem. El html no fija la letra.
- Unidad 0,5 rem. Texto e ícono 1 rem. Botón 2 rem. Padding y gap 0,5 rem. Radio de control 0,5 rem y de panel 1 rem. Margen de ventana 1 rem. Campo con etiqueta 3 rem. Centrar deja 1 rem de aire.
- Visto, con la letra del navegador en 16 px y el html sin fijarla: botón 2 rem, texto 1 rem, padding y gap 0,5 rem.

## 2026-12-19 · la letra chica es 0,75 rem

- Dan: el texto principal es 1 rem. La letra chica, captions y small print, es 0,75 rem.
- 0,75 rem queda en encabezados de dimensión, grupos del menú, etiquetas secundarias y la etiqueta flotante cuando sube. Botones, pestañas, formas y campos siguen en 1 rem.
- Visto: pestañas, botones y campos 1 rem. Dimensiones, grupos 0D–4D y la etiqueta Significante ya llena, 0,75 rem. El resto de la escala, múltiplos de 0,5 rem.

## 2026-12-19 · bordes concéntricos

- Dan pregunta cuánto padding se está dando, y pide bordes concéntricos. El padding es 0,5 rem. Un contenedor con padding y radio, y un control adentro, es concéntrico si el radio de adentro es el de afuera menos el padding. Si el padding es 0, los radios pueden ser iguales. El control conserva 0,5 rem; el contenedor crece en unidades de 0,5 rem.
- No eran concéntricos: forma conformada o enfocada, padding 0,5 y radio 0,5, con botón 0,5; menú, padding 0,5 y radio 0,5, con opción 0,5; tooltip, padding 0,5 y radio 0,5; fila de Hiperesfera y Esferas, padding 0,5 y radio 0,5, con campo o botón 0,5. Esos radios de contenedor pasan a 1 rem. Los paneles de Hiperesfera y Esferas, que envuelven esas filas, pasan a 1,5 rem.
- Ya lo eran, y se quedan: pestañas, pestañas del cero y Dimensiones, padding 0,5, radio 1, control 0,5. Una forma deformada mide lo de sus botones: padding 0, radio 0,5.
- Visto, letra 16 px: panel de pestañas padding 0,5, radio 1, pestaña 0,5. Forma conformada en Sandbox y en Canvas, también en Desagregada, padding visual 0,5, radio 1, botón 0,5. Menú de prueba y de metaforma padding 0,5, radio 1, opción 0,5. Dimensiones padding 0,5, radio 1, campo 0,5. Fila de Esferas padding 0,5, radio 1, campo 0,5; su panel radio 1,5.
- Una forma conformada dentro de otra, las dos de radio 1 y padding 0,5, no cumple a la vez el radio de la de afuera con sus botones y con la de adentro. Cada una se queda en 1 rem, concéntrica con sus propios botones.

## 2026-12-19 · padding y gap 0,375 rem

- Dan: "Redúcelo un poco". El padding y el gap bajan de 0,5 rem a 0,375 rem. Con la letra del navegador en 16, de 8 px a 6 px. El texto sigue en 1 rem, la letra chica en 0,75 rem, el botón en 2 rem y el ícono en 1 rem.
- Los bordes siguen concéntricos: radio de adentro = radio de afuera − padding. El control se queda en 0,5 rem. El contenedor con padding pasa a 0,875 rem, que es 0,5 + 0,375. Una forma deformada sigue en padding 0 y radio 0,5 rem. Una conformada o enfocada usa el padding nuevo y el radio concéntrico. El panel, el menú y el tooltip igual. Los paneles de Hiperesfera y Esferas, que envuelven filas de 0,875, pasan a 1,25 rem.
- El padding horizontal y el vertical siguen iguales. El fondo sigue negro.
- Visto, letra 16 px: pestañas padding 6, gap 6, radio 14, pestaña 8. Dimensiones padding 6, gap 6, radio 14, campo 8. Menú de prueba y de metaforma padding 6, gap 6, radio 14, opción 8. Tooltip padding 6, radio 14. Punto conformado en Flujo y Signo conformado en Cero Semiótico, padding 6, radio 14, botón 8. Forma deformada padding 0, radio 8. Fila de Hiperesfera y de Esferas padding 6, radio 14; su panel radio 20. En 1280×700, Metaformas terminó en Hipervolumen entero; al recorrer, el + se vio entero. Formas cupo entero. Texto 16, letra chica 12, botón 32, ícono 16.
- Una forma conformada dentro de otra, las dos de radio 0,875 y padding 0,375, sigue sin cumplir a la vez el radio de la de afuera con sus botones y con la de adentro. Cada una se queda concéntrica con sus propios botones.

## 2026-12-19 · pestañas y select, solo ícono

- Dan: "Que las pestañas sean solo ícono con tooltip". Hiperesfera, Esferas, Canvas y Sandbox quedan solo con el ícono. La palabra pasa al tooltip y al nombre accesible, como Metaformas, Formas y las vistas. Usan el mismo lado y el mismo ícono que los demás botones de solo ícono.
- Dan: "El select del sandbox igual". Y después: "Sus opciones sí con ícono y texto, pero la seleccionada solo ícono". El botón cerrado muestra el ícono de la prueba; la palabra va al tooltip y al nombre accesible. Las opciones del menú siguen con ícono y texto. El chevron sale: con la palabra era lo que lo hacía ver como select de texto, y Disposición y Orientación ya abren menú con solo el ícono.
- No se tocó el tooltip ni el lado del botón: el tooltip sigue en letra chica y el lado en φ rem.
- Visto, letra 16 px: las cuatro pestañas miden 25,88, el mismo lado que Formas y Wireframe, sin palabra visible. El tooltip dice Hiperesfera, Esferas, Canvas y Sandbox. El clic cambia de pestaña. El panel de pestañas sigue padding 6, gap 6, radio 14, control 8. El select cerrado muestra solo el ícono; el tooltip dice Cero Semiótico, Flujo o Foco según la prueba. Al abrir, cada opción muestra ícono y texto. Al elegir Flujo o Foco, el botón queda con el ícono de esa prueba.

## 2026-12-19 · tooltip con letra chica y botón de lado φ

- Dan: "El padding del tooltip quedó mal. Y debería ser small text". El tooltip usaba texto de 1 rem, line-height igual al texto y radio de panel 0,875 rem. Con padding 0,375 rem el alto era 1,75 rem y el radio 0,875 rem: una cápsula. El texto de 1 rem no era la letra chica. El padding de caja era 0,375 rem por los cuatro lados, pero el radio de la cápsula comía los lados y el renglón de 1 rem no coincidía con la tinta.
- El tooltip pasa a letra chica 0,75 rem, con line-height igual a esa letra. El padding se queda en 0,375 rem. No lleva un control adentro: el radio queda en el del control, 0,5 rem. Con alto 1,5 rem ya no es cápsula. El padding de caja sigue igual en horizontal y en vertical.
- Dan: "La relación ícono/área de un botón debería ser 1/φ rem". φ = (1+√5)/2. El ícono se queda en 1 rem. El lado del botón pasa a φ rem. El padding del botón sigue igual en horizontal y vertical: (lado − ícono) / 2. Una forma deformada sigue midiendo lo mismo que sus botones. Los botones de abajo a la derecha usan el mismo lado. El padding y el gap siguen en 0,375 rem. Los bordes siguen concéntricos: control 0,5 rem, contenedor 0,875 rem.
- Visto, letra 16 px: tooltip letra 12, padding 6, radio 8, alto 24; caja 6 por los cuatro lados. Botón 25,88 px de lado, ícono 16, razón 0,618. Padding del botón 4,94. Forma deformada en Cero Semiótico 25,88, igual que su botón. Conformada, el margen visual sigue en 6 y el radio en 14. Pestañas de Metaformas y botones de abajo a la derecha, el mismo lado. El padding y el gap no se subieron.

## 2026-12-19 · padding de texto 0,5 rem, selects que se transforman y tema

- Dan: "Para el texto que el padding si sea 0.5. Para botones, íconos y gaps que si sea el que tenemos". Donde hay texto, el padding pasa a 0,5 rem, horizontal y vertical. Un control con texto mide la letra de 1 rem más esos dos paddings. Botón de solo ícono, ícono y gap se quedan: gap 0,375 rem, lado φ rem, ícono 1 rem, padding del botón (lado − ícono) / 2. Los bordes siguen concéntricos con el padding de ese contenedor: solo ícono, padding 0,375 y radio 0,875; con texto, padding 0,5 y radio 1. La fila de Hiperesfera y Esferas usa el padding de texto; su panel, que la envuelve, radio 1,5.
- Un selector que tomaba por solo ícono a todo botón cuyo único elemento hijo es el ícono también tomaba la opción con ícono y palabra, porque el texto no es un elemento. Se quitó. El botón de solo ícono queda marcado como tal.
- Visto, letra 16 px: Detener flujo padding 8 por los cuatro lados, alto 32, letra 16. Opción Foco padding 8, alto 32. Select de metaforma Hipervolumen padding 8, alto 32. Tooltip padding 8, letra 12, radio 8. Gap de pestañas y de abajo a la derecha 6. Pestaña 25,88 de lado. Padding visual del botón de solo ícono 4,94. Panel de pestañas padding 6, radio 14. Fila de Hiperesfera padding 8, radio 16; su panel padding 8, radio 24.
- El select de prueba, Disposición y Orientación son un solo control. Cerrado, botón de solo ícono; la palabra va al tooltip. Al abrir, el mismo control crece hasta el menú en la mitad de DIS; las opciones llevan ícono y texto. El menú no sale al body. Al cerrar, vuelve al botón de 25,88. Abajo crece hacia arriba y a la izquierda; el de prueba, hacia abajo y centrado. La misma transformación corta para los tres.
- Los selects de metaforma del panel siguen con menú aparte. Medido en Cero Semiótico, Desagregada: botón Hipervolumen 116,8×32, panel 196,5×216, menú abierto 132,8×370, el pliegue con overflow hidden. El menú es más alto que el panel: no se fuerza la transformación.
- Tema: botón de solo ícono abajo a la derecha, con tooltip. Ciclo light, sistema, dark. Default sistema. Sistema sigue prefers-color-scheme y cambia si cambia el sistema. El tema se guarda en el mismo estado y vuelve al recargar. El botón muestra el ícono del tema elegido.
- Visto: de Sistema, un clic pasa a Oscuro, otro a Claro, otro a Sistema. Recarga con Claro lo conserva; al dejar Sistema, la recarga lo conserva. Con Sistema y el esquema del navegador en oscuro, fondo negro; al emular esquema claro, fondo blanco, y al volver a oscuro, negro. En claro el fondo es el extremo claro del mismo tono; Cero Semiótico e Hiperesfera centrada se leen. Las filas de foco, luz 15 % en oscuro, pasan a 85 % en claro para que el texto oscuro se lea.

## 2026-12-19 · tooltip a la izquierda, morph de un solo fondo y padding 1/φ

- Dan: "Para los botones de abajo a la derecha, que el tooltip sea izquierdo". El tooltip iba centrado debajo, o encima si no cabía. En los botones de abajo queda a la izquierda, centrado a lo alto del botón.
- Dan: el select del sandbox se abría raro y movía el tab bar. `#ex.sel.morph.abierto{align-self:start}` y el margen `(ancho cerrado − ancho abierto) / 2` lo corrían a la izquierda; al crecer, el select ensanchaba la columna de las pestañas. El select vive en un hueco del tamaño cerrado, debajo de las pestañas. Abre centrado. Las pestañas no cambian de sitio ni de ancho. Son dos componentes.
- El morph duraba DIS/2, el botón se apagaba y el fondo pasaba de la capa de botón (10 %) al de la lista. Ahora dura DIS: crece, el radio pasa al concéntrico, y el fondo del botón y el de la lista son el mismo en todo el morph. Disposición y Orientación igual. Al conformar o deformar, el padding y el alto siguen animando; el fondo de la forma no cambia.
- Dan: "Y si todos los paddings y gaps los hacemos 1/φ rem? Hazlo a ver como se ve". Padding y gap, un solo valor: 1/φ rem. Ícono 1 rem. Botón de solo ícono: 1 + 2/φ rem. Control con texto: letra + dos paddings. Radio de control se queda en 0,5 rem. Contenedor concéntrico: radio = 0,5 + 1/φ. El margen de la ventana sigue en 1 rem.
- Visto, letra 16 px: padding y gap 9,89. Botón de solo ícono 35,77.

## 2026-12-19 · padding y gap a 1/3 rem

- Dan: 1/φ rem quedó enorme. Preguntó cuánto había antes: gap y padding de ícono 0,375 rem, padding de texto 0,5 rem, botón de solo ícono φ rem. Luego: "A ver mejor 1/3 rem".
- Padding y gap, un solo valor: 1/3 rem. Ícono y letra 1 rem. Botón de solo ícono y control con texto: 1 + 2/3 rem. Radio de control 0,5 rem. Contenedor concéntrico: 0,5 + 1/3 rem.
- Visto, letra 16 px: padding y gap 5,33. Botón de solo ícono 26,66. Pestañas y campo Dimensiones: padding 5,33, radio 13,33. Select de prueba cerrado y abierto, centro 960; las pestañas siguen en x 893,35, ancho 133,30. Opción del menú: alto 26,66, padding 5,33. Control con texto alto 35,77, padding 9,89. Panel de pestañas, Metaformas, Dimensiones y forma conformada: padding 9,89, radio 17,89. Fila de Hiperesfera padding 9,89, radio 17,89; su panel radio 27,78. Tooltip de Centrar a la izquierda, a 9,55 del botón. Select de prueba cerrado y abierto, centro 960, igual que las pestañas; las pestañas en x 863,74, ancho 192,51, también con el menú abierto. Fondo del select rgba(33, 36, 44, 0,75) en oscuro y rgba(211, 214, 222, 0,75) en claro, el mismo cerrado y abierto. Signo conformado y deformado, fondo 18 %; una forma de adentro, 35 %, en los dos estados. Radio de control 8. En claro y en oscuro, Sandbox, el panel y Canvas.

## 2026-12-19 · fondos traslúcidos con blur

- Dan: "Creo que no están funcionando bien los fondos traslúcidos con blur. No veo detrás de los fondos". El relleno iba a 0,75 y el difuminado a 0,75 rem. El canvas y el SVG quedan detrás de la interfaz, y el desenfoque sí se aplicaba: las manchas grandes del dibujo teñían el tab bar. Un trazo de 3 px, al 40 %, quedaba plano dentro de la barra. El desenfoque de 12 px lo borraba. En las formas, el desenfoque estaba en `::before`, y `isolation: isolate` hacía que ese fondo mirara el grupo aislado y no el dibujo. Las filas de foco tenían el relleno y no difuminaban.
- Toda superficie sobre el dibujo usa `--a` 0,55 y `--blur` 0,25 rem. El difuminado pasa a `.forma` y a `.item`. El `::before` de la forma solo pinta. El menú interior de un morph no difumina otra vez. El panel de lado sigue sin fondo y sin desenfoque. El paso de luz sigue en 8 %.
- Visto, oscuro: tab bar rgba(18, 19, 23, 0,55) y blur 4 px. Encima del olivo, la barra queda en (62, 70, 63); el trazo púrpura, fuera (135, 104, 133), dentro (63, 59, 63). El botón, sobre el azul, (52, 61, 72); el trazo verde dentro (63, 73, 81). El panel de lado, transparente. En claro, tab bar rgba(232, 233, 237, 0,55) y blur 4 px; sobre el gris del dibujo, (191, 191, 194). Tooltip y menú de Orientación, el mismo relleno y el mismo blur. Forma: desenfoque en `.forma`, relleno 0,55 en `::before`.

## 2026-12-20 · el MGT primario, en palabras de Dan

- Dan: "Esto que te acabo de decir es FUNDAMENTAL, literalmente, para nuestro MGT". El texto quedó en `modelo/MGT.md`, Parte 1, "El MGT primario (palabras de Dan, 20 dic)". La fuente es ese texto. No se reescribió el sentido.
- En el mismo archivo, separado de ese texto, quedaron las decisiones y los abiertos del mismo mensaje, hipótesis 64 a 70. No se dan por buenas.
- Decisiones de ese mensaje, con sus palabras:
  - Punto soltado: "Un punto soltado sigue naciendo con su foco. Eso está bien. Y deformado ya para que si yo quiero lo conforme y vea qué tiene dentro". Por ahora, Punto y Curva.
  - Signo: "Signo si debería nacer con sus 3 formas, y cada forma tener un foco. Ya si quiero meter formas intermedias, por ejemplo un valor para el significante, vamos a tener que ver qué hacemos".
  - Dimensión mayor: las formas siguen en el panel. "De acuerdo, cómo proyectarlas sigue abierto".
  - Giro: "Justo se me hace que tenemos que ver cómo sería ese Giro (le puedes quitar el de Forma porque ya va a estar en el grupo de los controles de forma) para cada forma, pero vayamos viendo".
  - Hiperesfera y Esferas: "Bien, déjalas ocultas por ahora. Yo te aviso cuándo las vayamos a recuperar".
  - Sandbox: "Oculta también demostraciones. Es más, en el sandbox que solo tengamos Foco, Flujo, Faz, Volumen e Hipervolumen." Demostraciones, Cero Semiótico y Cuaternión Cero quedan ocultos por ahora.
- Hipótesis, no decidida: "El gris sería el interior de una forma sólida. Tal vez deberíamos tener formas llamada Sólido para diferenciar las que tienen relleno y los que no. Guarda esa hipótesis. Tal vez el relleno es una forma en sí misma, y cuándo unimos una superficie con un volumen se puede dar un sólido o algo así".
- Lectura de Dan, por checar contra el Punto actual: "El Punto sería un punto en el lienzo. Un Caracter sería un caracter en el lienzo. No confundamos una forma con la otra. Tanto un Punto como un Caracter serían formas para un foco. Y si entiendo bien, cada una de esas formas conformaría a un foco diferente. Eso hay que checarlo. En ese sentido, el Caracter tendría una forma (el caracter que pongamos en un campo), y un foco (El Foco), donde El Foco sería la forma y su foco sería lo que no podemos nombrar. Tiene sentido?"

## 2026-12-21 · una unidad de la retícula

- La retícula y las formas miden con el mismo paso: 64 px a zoom 1, en cualquier dimensión. El origen es el centro, unidad 0 y punto fuerte. Los fuertes marcan enteros; los tenues, mitades. Un punto va a 0; n puntos, a enteros simétricos: 2 en −1 y +1, 3 en −1, 0 y +1, 4 en −2, −1, +1 y +2. El diámetro de la esfera de una forma es un paso. El 64 % / 32 % y la caída lejana se quedan.


