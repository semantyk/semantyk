# Notas de la hiperesfera

## Operaciones entre focos (en pausa)

Dan pidió quitar Sumar y Encoger por ahora y volver a ellas cuando veamos operaciones e interacciones entre focos. El código completo está en la versión 1797459121-2c31 del artefacto (pestaña Esferas, función `size4`).

**Suma de n focos.** Cada foco era una flecha v = ρ·â del foco a su polo. La suma corría en tiempos exactos, u de 0 a 1 en cada uno:
1. Los focos se juntaban en el centro.
2. Cada flecha se llevaba, sin girar, a la punta de las anteriores (punta con cola).
3. De la segunda a la última, cada flecha v se juntaba con el resultado R que iba del centro a su cola: la punta de R avanzaba a R + u·v y la flecha se acortaba a |v|·(1 − u) con su punta fija.
   - En sentidos opuestos, las dos se acortaban igual mientras se anulaba el tramo común.
   - Si v era más larga, R pasaba por el foco y seguía con el sentido de v.
   - Todo dependía de forma continua de R y v, así que cambiar o quitar un foco a media suma no daba saltos.
4. Al final quedaba una sola flecha Σv con su esfera. Si se anulaban, todo regresaba al foco.

**Quitar un foco a media suma.** Un foco quitado salía de la lista solo cuando su turno del paso 3 no estaba en curso. Si su turno ya había pasado, se quitaba también su turno del tiempo.

**Encoger.** Multiplicaba todos los radios por k, de 1 a 0. En k = 0 los polos + y − se juntaban en el foco y quedaba un solo número.

**Etiqueta del resultado.** Llevaba los valores distintos de los focos juntados.

**Pruebas que había.** t5.js (sumas exactas, sin saltos), t6.js (quitar y ocultar a media suma), t7.js (giro de dirección a media suma).

## Demostraciones (el Sandbox de antes)

El Sandbox tiene ahora un select de experimentos. "Demostraciones" es el Sandbox de antes, sin cambios: Conmutación, = y ≠, Cadena y Monopolo. `demostraciones.html` es el artefacto completo como estaba antes del select (versión 1797494916-dfd9), para tener su fuente aparte; en `index.html` las mismas demostraciones siguen en `vista3` y `drawSandbox`.

## Cero Semiótico

El segundo experimento del Sandbox, en la pestaña que abre por omisión. Cada fila es una forma, y cada forma tiene la misma estructura, como un fractal: un solo renglón centrado con su grip, su select de meta-forma, su campo, su ojo (dice Ocultar o Mostrar, lo que hará) y su ×. El select de meta-forma muestra el sistema (MGT por omisión, o Semiótica) en las formas que tienen formas dentro, y el tipo (Texto o Esfera) en las formas simples del último nivel. El sistema da los nombres de sus formas (MGT: Foco, Forma inicial, Forma final; Semiótica: Objeto, Significado, Símbolo). Tocar su fondo la abre o la cierra; con el teclado, Tab recorre las formas y sus controles, y Enter sobre una forma la abre o la cierra. Cerrada, se dibuja como su forma final y su campo es el de esa forma final. La etiqueta de cada campo es un select con los papeles que da el sistema de la forma de afuera (siempre arriba y pequeña); elegir otro papel la cambia de lugar con la forma que lo tiene. Abierta, su campo se encoge a lo ancho y debajo aparecen sus tres formas en el mismo nivel, de arriba abajo Forma final, Forma inicial y Foco, cada una igual en un fondo más claro, hasta el nivel 2; lo de adentro aparece y desaparece con su fondo. Al final, el + vuelve a enfocar, vacía, la primera de las tres que falta. Un campo de texto vacío se pinta de rojo suave, para llenarlo o desenfocarlo, y el cursor de escritura es del color de la forma. El panel abraza su contenido: todos los campos miden lo que pide el valor más ancho, entre 120 y 240 px. Al abrir, la forma final se desliza y escala desde el lugar de la forma cerrada hasta el suyo, el foco y la forma inicial crecen desde su centro, y la esfera de Agregada crece desde la forma final; los contactos son exactos al estar cerrada y al estar abierta, no a medio camino. La × de una forma de adentro la desenfoca: encoge y se apaga en el dibujo, y su lugar en el panel se cierra. El orden importa: el grip cambia una forma de lugar con la más lejana de las otras cuyo centro pasó, con todo lo suyo, y así cambia su papel. El foco de la fila es una esfera y la fila está abierta. Sin bordes: las formas, botones y campos se distinguen solo por la luz de su fondo (15 % la fila, 20 y 25 % las de adentro). Los campos son de etiqueta flotante, con los estados de shadcn (el artefacto es un solo HTML con WebGL, sin React ni Tailwind, así que no se puede usar shadcn directamente), y dejan seleccionar texto y ver el cursor aunque la página no deje seleccionar. Sobre el fondo de una forma el puntero es una mano; dentro de un campo, el de texto. Arriba a la derecha, tres vistas solo con su ícono (su nombre en la ayuda): Desagregada (circles), Agregada (playstation-circle) y Unificada (circle). Al entrar la cámara mira de frente.

**Contacto.** Las letras son contornos de Inter Regular (OFL) incrustados; las curvas se aproximan con una poligonal inscrita de tolerancia 0,25 unidades de fuente (UPM 2048), así que el contacto es por el borde de cada letra con ese margen. Se usan solo los contornos exteriores y no hay kerning; un carácter que no está incrustado se dibuja como caja. El objeto sube a la altura en que toca a la vez al símbolo y al significado; si esa altura exacta no existe, toca a uno y queda lo más cerca posible del otro.

**Esfera de Agregada.** Es la más chica que contiene todo (Welzl sobre círculos y vértices del casco convexo); en 3D es exacta porque su centro queda en el plano del texto. Una hija abierta toca a las demás por su propia esfera contenedora.

**Textos.** Cada texto mira siempre a la cámara, pero su lugar gira con el modelo: en Desagregada y Agregada las formas quedan en el plano x-z de la escena, y en Unificada en el de la cámara. Visto de frente, los contactos son exactos; al girar, como los textos no giran con su plano, pueden encimarse o separarse. Cada texto es una placa plana (sus letras con su contorno, pintadas en sus píxeles) que entra al pelado de profundidad como una superficie más: una esfera delante lo atenúa según su opacidad, y él atenúa lo que está detrás. Su opacidad es la de una esfera vista de frente, 1 − (1 − 0,3)² = 0,51 (sus dos superficies), para que textos y esferas sean coherentes.

**Campos.** Un solo componente: el valor con su etiqueta flotante, que es un select del papel. Un campo de texto vacío se pinta de ámbar (falta información). Una forma Esfera muestra "Esfera" tenue y sin edición. Las formas nuevas nacen desenfocadas; el + las agrega. Los menús se abren en el body (no dentro del bloque que se mueve), por eso se ubican bien.

**Ancho.** Sin mínimo fijo: el ancho lo dan el valor y la etiqueta más largos, hasta 240 px.

**Transición al abrir o cerrar.** Una copia del campo visible se desliza (FLIP) hasta el lugar del campo de destino; los dos campos reales se ocultan mientras tanto.

**Raíces del contacto.** Dos raíces pueden caer entre dos muestras: en cada valle de |f| sin cambio de signo se busca su punto más bajo y, si cruza el cero, se parte el tramo ahí. Si f salta (no llega a cero), se toma el lado del salto con menor diferencia; si no hay cambio de signo, la altura más pareja se afina con sección áurea. Queda un salto real cuando una pieza que crece pasa de tocar a una a tocar a las dos a la vez (unas 0,005 unidades, con la pieza casi transparente) y un vaivén de hasta 0,002 mientras las piezas son mucho más chicas que sus vecinas.


**Estructura del panel.** Cada forma es una rejilla de cinco columnas (grip, meta-forma, campo, ojo, ×) con sus formas de adentro debajo, desde la columna de la meta-forma. Su fondo sube de luz por nivel (15, 20 y 25 %). Abrir o cerrar, el + y las formas desenfocadas usan un mismo plegado (la fila pasa de 0 a su alto) y su contenido se funde. Al abrir, el campo de la forma pasa a la forma de adentro con el papel de forma final (Símbolo en Semiótica), por correspondencia de papel y no por nombre. Cada forma de adentro también es un MGT.

**Pendiente: dónde toca el foco a una columna impar.** Hoy, con tres formas en la columna (las del cuaternión: i, j, k), el foco las toca a media altura, en j. Esa regla no tiene sustento: el 1 es igual de ortogonal a i, j y k. Dan (18 dic): dónde se tocan las formas "no es arbitrario" y se liga con el *blow-up* de la esfera de Riemann; se decide al llegar al cuaternión.
