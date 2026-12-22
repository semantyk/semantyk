<!--–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `CLAUDE.md`
@organization: Semantyk
@project: Ecosystem

@file: Contexto para trabajar el MGT v0.4 con Claude Code.

@created: 2026-12-18 17:30
@modified: 2026-12-18 20:50

@author: Semantyk Team
@maintainer: Daniel Bakas
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––-->

# MGT v0.4: contexto para Claude Code

Lee este archivo completo antes de responder o cambiar algo. Trabajas con Dan. Lo que está entre comillas son sus palabras.

## 1. Qué es esta carpeta

- **MGT** = Modelo General de Transformación. Esta carpeta es la v0.4 del repositorio (sigue a `v0.1`–`v0.3`, que son presentaciones).
- **Versiones:** la v0.4 del repositorio corresponde al **modelo interno v0.10**. Las versiones internas v0.5 a v0.10 quedan como historial en `modelo/versiones/`. No renombres esas versiones.
- Todo se trabajó antes en un canal de Claude (15–18 dic 2026) y se trajo aquí tal cual.

## 2. El fin (palabras de Dan)

- Fin: reconciliar lo que no se ha podido reconciliar. Gravedad–cuántica es el primer objetivo, no el único: "para llegar ahí, debemos darle al MGT todas las herramientas para que todos los problemas previos los pueda resolver, y detecte los patrones y correspondencias entre soluciones para lograr construir la de la gravedad y la cuántica."
- Problemas variados, no elegidos por su parecido con gravedad–cuántica: "hagamos el MGT flexible y robusto para reconciliar cualquier problema". Primero problemas históricos de solución conocida y verificables; sin solución, solo con éxito sostenido.
- Las pruebas sirven para abstraer consideraciones que el MGT tome en cuenta; cada avance acumula correspondencias.
- "No me asusta que fallemos. Me asusta que escondamos los fallos... Busquemos fallar!", hasta reconciliar las aparentes dualidades, "que en realidad y en el fondo son no-dualidades".
- "es mejor hacerlo con atención y bien, que rápido y mal."
- Tu encargo: mejorar el MGT continuamente, estudiando cuándo funcionó, cuándo no, por qué y cómo. Dile a Dan cómo sí, no por qué no.

## 3. Cómo entiende Dan el MGT

- Niveles: **Fondo ↔ Foco ↔ Forma inicial ↔ Transformación ↔ Forma final ↔ Fin**. Operaciones por par: enfocar/desenfocar, conformar/deformar, transformar/reformar, refinar/confinar, finalizar/definir. "Las isologías serían las líneas separadoras entre niveles".
- Cadena: la forma final de un paso es la inicial del siguiente; MGT anidados. De lejos una transformación, de cerca miles.
- **Isologías:** igualdades, correspondencias, isomorfismos entre formas.
- **El fondo nunca se define:** "lo mejor que podemos hacer sobre lo llamamos fondo es negar o rechazar las dualidades". Ve en Nāgārjuna la propuesta más fiel. "El MGT debe estudiar a Nagarjuna. No queremos inventar el hilo negro".
- Las transformaciones pierden información (1 + 1 = 2): "esas formas que se perdieron o que no hemos descubierto, son las que podrían reconciliar a otras".
- "Una pregunta es un hueco en el modelo". Describir recorre lo que ya tiene forma; descubrir entra al hueco.
- "Formalizar hace que se desvirtúe… al formalizarlo se conforma una forma". Cada formalización es una correspondencia, no el MGT.
- Detalle completo: `modelo/MGT.md` (con sus hipótesis numeradas), `modelo/preguntas.md` (Q1–Q23), `modelo/consideraciones.md` (PR-1–PR-14, IN-01–IN-04, HF-1–HF-9), `modelo/glosario.md`.

## 4. Reglas de Dan (no negociables)

1. **Rigor:** "no debemos auto-engañarnos. No debemos hacer trampas, maromas o parches acumulados." Vale también para el código y los dibujos del artefacto: una sola regla general, nunca un caso especial para que algo "se vea bien".
2. **El modelo no menciona pruebas:** "No debe haber mención de las pruebas o ejemplos en el MGT porque es un Modelo General de Transformación."
3. **Elegancia:** "La elegancia del MGT debe de vivir también en nuestra documentación"; nada de cochinero.
4. **Definiciones puras:** "que no inventemos propiedades en los sistemas, sino que seamos precisos con las definiciones con las que han sido declarados originalmente". "Debemos tomar sus definiciones más puras y esas corresponderlas". Un sistema de pensamiento = una carpeta o documento en `modelo/correspondencias/`.
5. **Pérdida de información:** registra en qué transformaciones y formas se pierde, con caminos de recuperación.
6. **"El fondo":** en conversación se dice "el fondo"; al publicar se redactará con símbolos "para no caer en que ese símbolo caiga en el vicio que los anteriores han caído".
7. **Hipótesis:** "Las hipótesis que vayamos conversando velas guardando": guárdalas en `modelo/MGT.md` como hipótesis de Dan, numeradas, con sus palabras y la fecha, sin preguntar. "Recuerda ir viendo nuestras hipótesis e ir validando o rechazando lo que vayamos descubriendo": al descubrir algo, anota en esa hipótesis si lo sostiene, lo corrige o lo contradice, sin darla por buena hasta que Dan lo diga.
8. **Algo nuevo:** "cuando realmente sea algo nuevo y extraordinario, quiero que primero investigues a profundidad si realmente lo es, y si lo es necesito y quiero que me lo digas."
9. **Cambios:** "Cuándo te pida cambios súbelos. Solo si es muy importante confirmar conmigo dime, sino vas."

## 5. Estructura de carpetas

```
modelo/      MGT.md, consideraciones.md, historial.md, glosario.md, preguntas.md,
             inventario.md, referencias.md, fuentes-pendientes.md,
             versiones/ (v0.5–v0.10), correspondencias/ (un sistema por carpeta)
metodo/      protocolo.md (vale desde E5; paso fijo: auditoría de definiciones)
pruebas/     hallazgos.md, informe.md, E1–E6 (E6 diseñada, sin correr)
artefactos/  hiperesfera/ (el artefacto "Hiperesfera • MGT")
archivo/     lo superado (contexto.md, protocolo_v0.6.md, rescate/, calculos/)
```

Nombres en minúsculas, sin acentos, sin fechas ni versiones en el nombre (salvo `modelo/versiones/`).

## 6. Nombres acordados

- **Espacios sin forma** (solo Enfocar/Desenfocar, sin Conformar/Deformar; visibles solo con wireframe): **Foco** = espacio 0D, **Flujo** = espacio 1D, **Faz** = espacio 2D, **Volumen** = espacio 3D, **Hipervolumen** = espacio 4D.
- **Formas** (dimensión de una forma): 0D **Punto**, 1D **Curva**, 2D **Superficie**. Esfera y Cubo son 3D; Hiperesfera e Hipercubo son 4D, sin heredar de Volumen ni de Hipervolumen. El MGT trabaja al nivel nD ("Ponlo al nivel de las XD").
- Di **"dirección"**, nunca "fase" ni "huella". Si usas otra palabra para algo ya nombrado, detéctalo y traza la correspondencia.

## 7. Cómo responderle a Dan

- Español. Muy conciso: pocas líneas.
- **Un solo mensaje**, bien numerado y estructurado. Piensa primero. Sin líneas vacías sueltas.
- Cada pregunta suya: repítela y da un poco de contexto antes de responder ("estoy perdiendo mucho el hilo").
- Explica simple, con ejemplos.
- En exploraciones largas: un tema a la vez y solo el siguiente paso.

## 8. Estado actual (18 dic 2026)

- **Modelo:** v0.10 interno; hipótesis hasta la 63 en `modelo/MGT.md`.
- **Pruebas:** E1–E6 y las anteriores son legado (Dan, 18 dic). Las pruebas actuales son Foco, Flujo, Faz, Volumen (3D) e Hipervolumen (4D). Foco es la que se ha probado bien; se está viendo Faz.
- **Artefacto, versión v127:**
  - Cambiar de prueba se funde (panel y dibujo se apagan y encienden). Vista de inicio en cada prueba: Rotar desactivado, Isométrica, Profunda Positiva. Dan: lo que falla en los dibujos se verá al subir de dimensión.
  - Soltar Foco, Flujo, Faz, Volumen o Hipervolumen solo enfoca ese espacio (0D a 4D). Las metaformas sin forma se ven punteadas y sin fondo también en la lista. Esfera y Cubo, e Hiperesfera e Hipercubo, quedan al mismo nivel que las demás de su dimensión. Sin espacio, una forma soltada no se crea.
  - El espacio, en todas las pruebas, ya no se conforma ni deforma: solo su dimensión y Desenfocar; botón sin fondo y con borde punteado. En 0D no hay Enfocar: no hay nada más que enfocar que el foco. En 1D y arriba, Enfocar se queda. Las formas sí tienen su fondo normal.
  - Prueba **Faz**: el espacio 2D, sin forma, visible con wireframe (hip. 53). El punto lleno sin letra sigue en Flujo. El ícono de la prueba es el de forma. Flujo y Faz comparten la separación de sus puntos, a 32 píxeles, y los dos llegan al borde de la vista.
  - El punto ya no tiene campo: la letra todavía no llega. En el Flujo caben un punto, dos puntos, o una Curva entre esos dos puntos (hip. 51). La curva de puntos sin letra se ve con o sin wireframe.
  - Bajo un punto, indentado, hay un solo Foco (hip. 52). El Foco no se conforma ni se deforma, y no tiene Enfocar. Si se desenfoca, el punto puede volver a enfocarlo; no cabe un segundo.
  - Cero Semiótico arranca con el Signo "0" directo en el Flujo, sin Curva (hip. 47–48): referente = lo que no podemos nombrar, significado = el foco, significante/Forma = "0".
  - El flujo y la faz se ven punteados, con la misma separación, e infinitos al rotar. Lista completa de metaformas en todas las pruebas.
  - En el Flujo, arrastrar mueve la cámara solo en el eje del flujo; en la Faz, en los dos ejes del plano (hip. 54). El select de prueba muestra ícono y palabra. Después de Faz están Volumen (cubo) e Hipervolumen (hexagon-3d) (hip. 55).
  - El dibujo del espacio llena la ventana. El padding se queda en la interfaz.
  - Los puntos del wireframe del espacio tienen el mismo tamaño en Foco, Flujo, Faz, Volumen e Hipervolumen. Flujo y Faz van a 32 píxeles. Salen del punto del centro, y lo que se agrega cae sobre esas unidades (hip. 59).
  - Al arrastrar, las formas y los puntos del espacio se corren juntos (hip. 57). En la Faz, rotar gira el plano (hip. 58).
  - Las filas sin forma difuminan el wireframe de atrás, sin fondo de luminosidad. Al enfocar una forma o una metaforma sin elegir, se abre su select.
  - El espacio llega a su dimensión en el mismo tiempo que los demás cambios: la retícula de antes se va y la nueva entra. Si las metaformas ya son las de inicio, al cambiar de prueba la lista se queda.
  - Una forma deformada en el panel mide lo mismo que sus botones. Conformada o enfocada, conserva el margen alrededor de sus botones, y ese margen entra y sale en el mismo tiempo que los demás cambios.
  - El wireframe tiene nivel de detalle: al acercar entran fundidos los puntos de en medio; al alejar se van fundidos y la separación vuelve a leerse (hip. 60).
  - Centrar deja el centro de lo dibujado en el centro del hueco visible: el canvas llena la ventana, y el contenido no se encima con el panel ni con los controles. Queda el mismo aire, 16 píxeles, respecto de esa interfaz y de los bordes de la ventana (hips. 61–63).
  - **Canvas**, a la izquierda de Sandbox: un campo con la palabra Dimensiones, "X Dimensiones". Solo enteros no negativos, sin tope en 4. Ahí caben metaformas o formas de distintas dimensiones; cambiar la dimensión no las quita, solo cambia su representación. Sandbox sigue con el select de pruebas. El estado de Canvas se guarda aparte.
  - Canvas, representación vista, no aceptada: Dan dijo que quedarse no conserva la topología; una forma de más dimensiones se proyecta, una de menos puede quedarse, y si coinciden se representa en su dimensión. La proyección que el dibujo ya tiene es `ve4`, de 4D a 3D. No hay proyección definida hacia un espacio de 0D, 1D o 2D, ni de 3D, 2D o 1D hacia un espacio menor, ni por encima de 4D: esos pares no se inventaron. Si la dimensión es mayor que 4, no hay dibujo propio: la retícula cae en la de 4D y el espacio se nombra nD.
- **Pendientes del artefacto:**
  1. El espacio 4D de Cero Semiótico también perdió conformar.
  2. Sin wireframe se ven el Punto y la Curva de puntos sin letra. Las metaformas sin dimensión no se pueden soltar ni avisan. Las sin forma aún se conforman y deforman en la fila. Las formas 3D y 4D quedan sin nombre de metaforma: Volumen e Hipervolumen pasaron a ser espacios.
  3. El Signo (3D) no cabe en el Flujo (1D) con la regla actual; opciones propuestas en `artefactos/hiperesfera/notas.md` y en el historial.
  4. El "0" encima de "Cero" (Dan: "no está roto").
  5. Canvas, dimensión mayor que 4: no hay retícula propia ni dibujo de una forma de más de 4D. El select del espacio en el panel sigue en 0D–4D. Falta que Dan confirme qué debe verse.
  6. Canvas, proyección: el dibujo solo proyecta de 4D a 3D, con `ve4`. No hay proyección definida de una forma a un espacio de 0D, 1D o 2D, ni de 3D, 2D o 1D a un espacio menor. Esos pares se dejaron con el dibujo de ahora. Falta que Dan diga qué proyección usar.
- **Preguntas abiertas a Dan:**
  1. ¿El espacio nace en la dimensión de la metaforma que se suelte (Foco en 0D, Flujo en 1D) en vez de 4D?
  2. ¿Proyección central del hiperespacio?
  3. ¿Esfera, Cubo, Hiperesfera e Hipercubo se quedan sin mover?
  4. ¿Aplicar "0D deformado" a los Puntos-letra? (choca con v109–v110).
  5. Propuestas sin respuesta: renombrar el campo "Forma" a "Símbolo"; dibujar ≠ como frontera y = como coincidencia; en Desagregada, la conformada también con esfera.
  6. "Si pongo una forma sobre otra, podría conformarla?" Lo visto está en el historial del 18 dic. No es una regla aceptada.
  7. "Por qué si la cámara rota y le pico centrar no centra?" Lo visto está en el historial del 18 dic. No es una regla aceptada.
- Fuentes que Dan quizá consiga: `modelo/fuentes-pendientes.md`.

## 9. Correr y probar el artefacto

- `artefactos/hiperesfera/index.html` es un solo HTML autónomo (WebGL, sin build). Ábrelo con doble clic o `open artefactos/hiperesfera/index.html`; al guardar, recarga el navegador.
- Única dependencia externa: los íconos de Tabler desde `cdn.jsdelivr.net` (sin internet, faltan los íconos; nada más). No depende del runtime de claude.ai.
- Para ver los cambios al guardar, sírvelo con recarga: `CHOKIDAR_USEPOLLING=1 npx --yes live-server src/apps/sandbox/poc/mgt/doc/v0.4/artefactos/hiperesfera --port=8000 --host=127.0.0.1 --no-browser` y abre `http://localhost:8000`. En esta máquina el vigilante nativo no detecta el cambio; el sondeo sí. `python3 -m http.server` no recarga solo.
- `geo.js` es la geometría de las letras y el contacto, copiada también dentro de `index.html`; `demostraciones.html` es el Sandbox anterior; `run.js` corre el script en Node con un DOM falso (`node artefactos/hiperesfera/run.js artefactos/hiperesfera/index.html`).
- Las pruebas jsdom de las rondas anteriores (`v125`, `foco125`, `toque125`, `geo118`: 431 casos) no se conservaron. Si las rehaces, ponlas en `artefactos/hiperesfera/pruebas/`.
- Prueba siempre con clics reales en el navegador, además de las pruebas automáticas: en v124 un fallo solo se veía con un clic real.
- Al terminar cada cambio: anótalo en `modelo/historial.md`.
