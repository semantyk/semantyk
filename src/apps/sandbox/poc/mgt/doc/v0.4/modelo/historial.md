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
