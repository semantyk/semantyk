# MGT: Biblioteca de consideraciones v2

2026-12-15 · Dan

La v2 ordena lo aprendido con el propio MGT: por componente y, dentro de cada uno, por operación. Cada entrada dice qué rasgo de un problema pide esa operación sobre ese componente, cuándo aplica y cuándo se vuelve jaula. Sustituye a la v1.

## Cómo usarla

1. Describe el problema como MGT: foco, forma inicial (con su meta-modelo), transformador, transformación, forma final, fin si lo hay, y las dos isologías.
2. En cada componente, busca la entrada cuyo rasgo tiene tu problema. La entrada dice qué operación aplicar.
3. Revisa la señal de jaula: la misma operación que abre un problema puede encerrar otro.
4. Mide con la sección de isología. La falla es dato: ubica en qué componente falló y vuelve al paso 2.

**Mapa**

| Componente | Pregunta | Operaciones con entrada |
| --- | --- | --- |
| Foco | ¿Qué es? | Desenfocar (FO-01), Unificar focos (FO-02), Distinguir (FO-03) |
| Forma inicial | ¿Cómo es? | Desenfocar un supuesto (FI-01, FI-02), Desenfocar una estructura (FI-03), Distinguir partes (FI-04), Sustituir el arranque (FI-05) |
| Isología y medición | ¿Equivale? | Detectar el hueco (IS-01), Reconocer lo que ya está (IS-02), Pesar (IS-03, IS-04), Decidir (IS-05), Distinguir medición y forma (IS-06), Agregar una medición (IS-07), Unificar impresiones (IS-08), Línea base (IS-09) |
| Transformador | ¿Quién o qué cambia? | Distinguir del cambio (TD-01), Sustituir la potencia (TD-02), Persistir o diagnosticar (TD-03) |
| Transformación | ¿Cómo cambia? | Agregar una forma (TR-01, TR-02), Cambiar de nivel (TR-03), Acoplar (TR-04), Aprovechar la pérdida (TR-05), Invertir la dirección (TR-06), Sustituir (TR-07), Ampliar la frontera (TR-08), Medir en pequeño (TR-09) |
| Forma final | ¿Cómo será? | Recuperar las anteriores (FF-01), Predecir algo nuevo (FF-02) |
| Fin | ¿Para qué es? | Declarar el fin (FN-01), Distinguir fines (FN-02), Transformar la transformación (FN-03) |

**Fuerza de la evidencia:** Fuerte: ninguna todavía. Moderada: a ciegas o verificada por código, con pocos casos. Débil: desenlace conocido o calificación propia. Inferida: maniobra del equipo sin MGT o deducción del marco, sin probar.

**Abreviaturas:** S1-nn = caso nn de la Serie 1; S2 Rn = Serie 2, ronda n; Lab Rn Pk = laboratorio, ronda n, problema k.

**Cómo crece:** cada entrada tiene un id que nunca se reutiliza. La evidencia nueva se agrega con fecha en "Visto en". Una entrada cambia de fuerza solo con problemas que no la ajustaron. Solo entran formas generales, nunca un truco de un problema.

## Foco

### FO-01 · Desenfocar distinciones que el fin no usa
- **Rasgo del problema:** el foco trae distinciones que el fin no usa y que ocultan la forma.
- **Aplica si:** dos configuraciones distintas del foco dan lo mismo para el fin.
- **Jaula si:** se junta una distinción que el fin sí necesita; la forma final deja de distinguir lo que importa.
- **Visto en:** puentes de Königsberg, S1-43 (matemáticas); Shannon, S1-40 (información). Débil.
- **Alta:** 2026-12-15.

### FO-02 · Unificar focos
- **Rasgo del problema:** dos focos tratados como distintos conservan la misma forma bajo la transformación.
- **Aplica si:** sus isologías coinciden en todos los terrenos medidos.
- **Jaula si:** coinciden solo en un terreno; fuera de él vuelven a distinguirse.
- **Visto en:** Maxwell, S1-15 (física); Darwin y Mendel, S1-12 (biología). Débil.
- **Alta:** 2026-12-15.

### FO-03 · Distinguir contenido y soporte
- **Rasgo del problema:** un foco cambia a dos ritmos o en dos niveles a la vez.
- **Aplica si:** al separarlo, una de las partes queda invariante frente a los cambios de la otra.
- **Jaula si:** separar multiplica focos sin crear ninguna invariancia.
- **Visto en:** Codd, S1-13 (datos); paquetes, S1-21 (telecomunicaciones); Shannon, S1-40. Débil.
- **Alta:** 2026-12-15.

## Forma inicial

### FI-01 · Desenfocar un supuesto del meta-modelo
- **Rasgo del problema:** el hueco depende de un supuesto que nadie probó en el terreno del hueco.
- **Aplica si:** solo lo sostiene la costumbre y, al quitarlo, la isología cierra con menos formas agregadas.
- **Jaula si:** lo sostiene una invariancia probada en ese terreno; entonces toca agregar una forma (TR-01). En Pauli, S1-02, desenfocar la conservación de la energía era la opción equivocada.
- **Visto en:** Einstein 1905, S1-01, y Planck, S1-11 (física); deriva continental, S1-10 (geología); Lineal B, S1-20 (lingüística); Chicxulub, S1-33 (paleontología). Débil: desenlace conocido.
- **Alta:** 2026-12-15.

### FI-02 · Desenfocar completo, no a medias
- **Rasgo del problema:** después de desenfocar un supuesto siguen haciendo falta formas ad hoc.
- **Aplica si:** queda otro supuesto del que dependen esas formas.
- **Jaula si:** se desenfoca todo lo vinculado sin medir el balance y se pierden isologías sostenidas.
- **Visto en:** Poincaré frente a Einstein, S1-01; Copérnico, S1-14 (astronomía). Débil.
- **Alta:** 2026-12-15.

### FI-03 · Desenfocar una estructura impuesta
- **Rasgo del problema:** a la forma inicial se le impuso una estructura (simetría, red, álgebra) porque suele servir.
- **Aplica si:** varias versiones de la estructura dan el mismo valor, o en un caso pequeño el objetivo no cabe en ella.
- **Jaula si:** el objetivo sí cabe; quitarla pierde la ventaja.
- **Visto en:** a favor de quitarla, Lab R3 P5 (0 contra 2 sin MGT) y P7 (0 contra 1; las variantes con Z_k se estancan en 210 de 212). A favor de conservarla, Lab R3 P1 (Schur, 3 contra 2; 112 con simetría frente a 99 sin ella). La paridad, S1-50, es la misma forma en una teoría física. Moderada: verificada por código, pocos casos.
- **Alta:** 2026-12-15.

### FI-04 · Distinguir las partes de una propuesta
- **Rasgo del problema:** la forma inicial es una propuesta que mezcla isologías ciertas y falsas.
- **Aplica si:** cada parte se puede medir por separado.
- **Jaula si:** la propuesta solo funciona como un todo.
- **Visto en:** frenología, S1-27 (neurociencia); Lysenko, S1-34 (genética); vacunas y autismo, S1-37 (medicina); Kahneman y Tversky, S1-46 (economía). Débil.
- **Alta:** 2026-12-15.

### FI-05 · Sustituir el arranque
- **Rasgo del problema:** el valor se atora desde una sola forma inicial.
- **Aplica si:** formas iniciales distintas llegan a valores distintos, existe un caso vecino ya resuelto del cual partir, o hay formas parciales buenas que se pueden combinar.
- **Jaula si:** se varía sin medir; donde una estructura cabe, gana la estructura (FI-03).
- **Visto en:** Lab R2 y R3, el equipo sin MGT ganó con muchos arranques y combinando soluciones (P4). Inferida.
- **Alta:** 2026-12-15.

## Isología y medición

### IS-01 · Detectar el hueco y nombrar la barrera
- **Rasgo del problema:** la forma inicial no corresponde con la entrada de la herramienta estándar, o su salida no corresponde con la forma final.
- **Aplica si:** se puede nombrar qué invariante no se controla, qué se pierde y dónde.
- **Jaula si:** el diagnóstico se toma por solución; ver la barrera no la rompe (TR-02).
- **Visto en:** S2 R3, barrera bien vista 9/10 (4 completas, 5 parciales); S2 R4, 6/10 más 4 parciales; problemas de varias áreas de las matemáticas. Moderada: a ciegas, sin control.
- **Alta:** 2026-12-15.

### IS-02 · Reconocer lo que ya está
- **Rasgo del problema:** la correspondencia ya aparece en las ecuaciones o los datos, pero nadie la toma como real.
- **Aplica si:** la isología está medida y el meta-modelo la admite.
- **Jaula si:** es un parecido sin medición que lo sostenga.
- **Visto en:** Dirac, S1-03 (física); ADN, S1-18 (biología); Lineal B, S1-20; endosimbiosis, S1-41; penicilina, S1-42; úlceras, S1-49 (medicina); y S1-01, 11 y 33. Débil.
- **Alta:** 2026-12-15.

### IS-03 · Pesar un supuesto por sus invariancias en su terreno
- **Rasgo del problema:** hay que elegir entre desenfocar un supuesto (FI-01) o agregar una forma (TR-01).
- **Aplica si:** se puede contar qué invariancias lo sostienen y dónde se probaron.
- **Jaula si:** se lleva una invariancia fuera de su terreno.
- **Visto en:** 11 casos de S1 en física, química, biología y geología (02, 07, 10, 12, 15, 17, 22, 25, 26, 34, 35). En contra: Vulcano, S1-04, falló y dio la regla del terreno; la paridad, S1-50, se salvó por ella. Débil.
- **Alta:** 2026-12-15.

### IS-04 · Contar el consenso como impresión acumulada
- **Rasgo del problema:** hay una opinión establecida sobre el problema.
- **Aplica si:** se usa como evidencia de qué isologías se han conservado.
- **Jaula si:** se toma por verdad y se deja de buscar el supuesto que todos comparten sin probar (FI-01).
- **Visto en:** S2 R1, decisión 7/10 contra 9/10 del consenso, al desconfiar de él. Moderada.
- **Alta:** 2026-12-15.

### IS-05 · Decidir con el balance: aceptar, rechazar o suspender
- **Rasgo del problema:** hay varias formas candidatas para cerrar el hueco.
- **Aplica si:** se pueden contar isologías conservadas menos formas agregadas. Aceptar como provisional; rechazar si necesita formas que no predicen nada nuevo; suspender si ninguna medición distingue.
- **Jaula si:** se suspende sin plan para medir (IS-07).
- **Visto en:** Aristarco, S1-29 (astronomía), falló por no suspender; 9 rechazos correctos en física, química, biología y medicina (S1-22, 24, 25, 26, 28, 34 a 37). Débil.
- **Alta:** 2026-12-15.

### IS-06 · Distinguir la medición de la forma
- **Rasgo del problema:** una predicción falla.
- **Aplica si:** la cadena entre el fenómeno y el dato es otro MGT con su propio hueco.
- **Jaula si:** toda falla se culpa a la medición y la forma queda a salvo de refutarse.
- **Visto en:** Big Bang, S1-31 (cosmología); neutrinos más rápidos que la luz, S1-35. También nuestras pruebas: títulos filtrados en S2 R2 a R4 y condiciones desiguales en Diagnóstico (88/240 contra 112/240). Débil en S1; las fallas de nuestras pruebas son hechos.
- **Alta:** 2026-12-15.

### IS-07 · Agregar una medición que distinga
- **Rasgo del problema:** dos opciones explican igual todo lo que hoy se mide.
- **Aplica si:** se puede construir una medición cuyas isologías difieran según cuál opción sea cierta.
- **Jaula si:** la medición nueva vuelve a confirmar a las dos.
- **Visto en:** Einstein, Bohr y Bell, S1-45 (física); Toyota y NUMMI, S1-47 (organizaciones); ondas gravitacionales, S1-38. Débil.
- **Alta:** 2026-12-15.

### IS-08 · Unificar impresiones independientes
- **Rasgo del problema:** el resultado depende de quién lo espera.
- **Aplica si:** la impresión aparece en focos independientes y en varias cadenas de medición.
- **Jaula si:** se exige independencia donde todavía no puede haberla.
- **Visto en:** rayos N, S1-24; memoria del agua, S1-26; canales de Marte, S1-28; generación espontánea, S1-36; átomos, S1-39. Débil.
- **Alta:** 2026-12-15.

### IS-09 · Medir contra una línea base
- **Rasgo del problema:** se afirma que una forma mejora una transformación.
- **Aplica si:** se mide la misma transformación sin esa forma, en las mismas condiciones.
- **Jaula si:** el control corre en condiciones distintas (Diagnóstico).
- **Visto en:** plomo en la gasolina, S1-48 (salud ambiental); la falta de línea base fue una trampa de S1; solo S2 R4 y el laboratorio miden el efecto del MGT. Débil.
- **Alta:** 2026-12-15.

## Transformador

### TD-01 · Distinguir la transformación de su transformador
- **Rasgo del problema:** se rechaza un cambio porque no se sabe qué lo produce.
- **Aplica si:** las isologías entre forma inicial y final prueban que el cambio ocurrió; el transformador queda como hueco abierto.
- **Jaula si:** se acepta el cambio sin impresiones independientes (IS-08).
- **Visto en:** deriva continental, S1-10; Darwin y Mendel, S1-12; Codd, S1-13; Semmelweis, S1-16; paquetes, S1-21; Snow, S1-30; penicilina, S1-42. Débil.
- **Alta:** 2026-12-15.

### TD-02 · Sustituir la potencia antes que la forma
- **Rasgo del problema:** el valor mejora poco con una forma que sí cabe.
- **Aplica si:** más tiempo o un motor más rápido mejoran el valor sin cambiar la forma.
- **Jaula si:** la forma no cabe (FI-03); más potencia solo repite el valor.
- **Visto en:** Lab R2, el equipo sin MGT pasó de Python a C. Inferida.
- **Alta:** 2026-12-15.

### TD-03 · Persistir o diagnosticar
- **Rasgo del problema:** un ciclo de intentos que se pueden medir.
- **Aplica si:** mientras la isología mejora, persistir; al estancarse dos veces, ubicar el bloqueo en su componente (potencia, arranque, método o medición) antes de cambiar de operación; no rendirse mientras queden intentos.
- **Jaula si:** se persiste en una forma que no cabe (FI-03).
- **Visto en:** Lab R2, sin MGT 32/32 con 32 intentos de media frente a 31/32 con 42; Lab R3, el MGT fue más rápido en lo estructural (P3, 4 intentos contra 7 a 11) pero se rindió antes (unos 75 contra 96). Moderada, mixta.
- **Alta:** 2026-12-15.

## Transformación

### TR-01 · Agregar una forma
- **Rasgo del problema:** el supuesto que bloquea está sostenido por invariancias (IS-03) y no se puede desenfocar.
- **Aplica si:** la forma nueva predice algo medible y lo que gana vence a lo que paga.
- **Jaula si:** no predice nada nuevo (forma ad hoc) o solo reformula la meta.
- **Visto en:** Pauli, S1-02; Neptuno, S1-04; Semmelweis, S1-16; Mendeléyev, S1-17; Snow, S1-30. En contra: Vulcano, S1-04. Al resolver, los lemas reales traían una cantidad nueva, pero el MGT coincidió solo 2/10 (S2 R4) y "Encuentra el lema" quedó 41/70 contra 40/70. Débil, mixta.
- **Alta:** 2026-12-15.

### TR-02 · Agregar la pieza que rompe la barrera
- **Rasgo del problema:** la barrera está nombrada (IS-01) y la herramienta estándar casi sirve.
- **Aplica si:** se generan al menos 3 candidatos con operaciones distintas y cada uno dice qué parte de la barrera rompe; se prefiere "método de siempre más pieza nueva".
- **Jaula si:** el candidato rompe la barrera solo de palabra; sin construirse, es una forma ad hoc.
- **Visto en:** S2 R4, idea clave 5/4/1 contra 2/5/3 sin MGT; sin esta regla, S2 R3 quedó 1/7/2. Moderada: el mejor resultado de todas las pruebas, a ciegas, 10 problemas.
- **Alta:** 2026-12-15.

### TR-03 · Cambiar de nivel
- **Rasgo del problema:** una regularidad de un nivel sale de muchos elementos de otro.
- **Aplica si:** la forma gruesa se deriva como impresión de la fina.
- **Jaula si:** el nivel fino no tiene isología medible.
- **Visto en:** Boltzmann, S1-07 (física); Darwin y Mendel, S1-12; Phillips, S1-19 (economía); Gödel, S1-32 (lógica). Débil.
- **Alta:** 2026-12-15.

### TR-04 · Acoplar
- **Rasgo del problema:** una forma tiene una propiedad probada que a otra le falta.
- **Aplica si:** al unirlas, la isología de la forma rígida se impone a la otra.
- **Jaula si:** sus isologías chocan y la forma unida no conserva ninguna.
- **Visto en:** grupos no sóficos, S1-08 (matemáticas, a ciegas, parcial); endosimbiosis, S1-41 (biología). Débil.
- **Alta:** 2026-12-15.

### TR-05 · Aprovechar la pérdida
- **Rasgo del problema:** se sabe con precisión qué no conserva una transformación.
- **Aplica si:** se pueden construir formas que difieren solo en eso.
- **Jaula si:** la pérdida no está caracterizada.
- **Visto en:** rigidez de Connes, S1-09 (matemáticas, a ciegas). Débil: un caso.
- **Alta:** 2026-12-15.

### TR-06 · Invertir la dirección
- **Rasgo del problema:** lo que se cree que sale de una forma podría estar entrando, o al revés.
- **Aplica si:** con la dirección invertida, las isologías medidas cuadran sin formas extra.
- **Jaula si:** invertir obliga a agregar formas.
- **Visto en:** flogisto, S1-06 (química). Débil, candidata: un caso.
- **Alta:** 2026-12-15.

### TR-07 · Sustituir una forma
- **Rasgo del problema:** la forma usada conserva casi todo, pero falla siempre en el mismo punto.
- **Aplica si:** otra forma conserva lo mismo y cierra ese punto.
- **Jaula si:** la nueva pierde isologías que la vieja tenía.
- **Visto en:** ADN, S1-18 (biología molecular); Kepler, en el catálogo de operaciones. Débil.
- **Alta:** 2026-12-15.

### TR-08 · Ampliar la frontera de lo válido
- **Rasgo del problema:** casi toda forma cercana viola la condición del problema.
- **Aplica si:** se admiten formas inválidas con una penalización y se llega a la válida desde fuera.
- **Jaula si:** la penalización es débil y la búsqueda nunca vuelve a lo válido.
- **Visto en:** Lab R3 P7, el equipo sin MGT resolvió 1 así; P5 se calibró con penalización. Inferida.
- **Alta:** 2026-12-15.

### TR-09 · Medir la transformación en pequeño
- **Rasgo del problema:** existe un caso mínimo que se puede verificar.
- **Aplica si:** cada candidato se prueba ahí antes de seguir; el que falla se descarta y la falla alimenta el siguiente.
- **Jaula si:** el caso pequeño no comparte la barrera del real.
- **Visto en:** T18 de la prueba de Diagnóstico, que probó candidatos con código y los descartó; el ciclo del laboratorio; en "Encuentra el lema" la regla no se cumplió. Débil.
- **Alta:** 2026-12-15.

## Forma final

### FF-01 · Recuperar las formas anteriores en su terreno
- **Rasgo del problema:** la forma final reemplaza a formas que funcionaban.
- **Aplica si:** la nueva tiene isología parcial con cada forma anterior en el terreno de esa forma (reconciliación).
- **Jaula si:** recupera una y pierde otra sin decirlo.
- **Visto en:** las unificaciones aprobadas de S1 lo cumplen (Einstein, S1-01; Maxwell, S1-15), pero ninguna prueba lo pidió como paso. Inferida.
- **Alta:** 2026-12-15.

### FF-02 · Predecir algo nuevo y medible
- **Rasgo del problema:** hay que aceptar una forma final que aún no se confirma.
- **Aplica si:** predice algo que ninguna forma anterior predecía y que se puede medir.
- **Jaula si:** la predicción aún no se puede medir y se toma por ad hoc; eso pide suspender (IS-05), no rechazar.
- **Visto en:** Pauli, S1-02; Mendeléyev, S1-17; átomos, S1-39. Débil.
- **Alta:** 2026-12-15.

## Fin

### FN-01 · Declarar el fin antes de desenfocar
- **Rasgo del problema:** la misma transformación se juzga buena o mala según quién la use.
- **Aplica si:** declarar el fin dice qué distinciones conservar: todo, lo esencial o lo mínimo.
- **Jaula si:** se declara un fin donde la transformación es teleomática (solo leyes).
- **Visto en:** Königsberg, S1-43; Shannon, S1-40; el ejemplo de calidad del agua del marco (67 % contra 100 % según el fin), sin prueba. Débil.
- **Alta:** 2026-12-15.

### FN-02 · Distinguir fines
- **Rasgo del problema:** dos formas parecen rivales, o parecen equivalentes.
- **Aplica si:** el transformador actúa para un fin; al nombrarlo se rompe la simetría aparente, o las rivales resultan correctas para fines distintos.
- **Jaula si:** se atribuye un fin a un transformador que no lo tiene.
- **Visto en:** Monty Hall, S1-44 (probabilidad); Kahneman y Tversky, S1-46. Débil.
- **Alta:** 2026-12-15.

### FN-03 · Transformar la transformación cuando cambia el fin
- **Rasgo del problema:** el fin cambió a mitad del camino.
- **Aplica si:** se trata como un MGT nuevo y se revisa la transformación.
- **Jaula si:** se conserva la transformación vieja y se mide con el fin nuevo.
- **Visto en:** ninguna prueba; viene del marco v0.5. Inferida.
- **Alta:** 2026-12-15.

## Correspondencias entre consideraciones

1. **Una forma abre o encierra:** FI-03, IS-03 e IS-04 son la misma consideración en tres componentes. Una estructura, una invariancia o un consenso valen en el terreno donde se probaron y encierran fuera de él. Aparece en física (paridad, Vulcano) y en búsqueda combinatoria (P5, P7).
2. **Ver el hueco no es cerrarlo:** IS-01 tiene la mejor evidencia y TR-01 la más débil. El MGT ve bien la isología inicial y construye mal la forma nueva; TR-02, que une ambas, dio la mayor mejora.
3. **Desenfocar y agregar son una sola decisión:** IS-02, IS-03, FI-01 y TR-01. Primero reconocer lo que ya está, luego pesar, y según el peso desenfocar o agregar.
4. **Distinguir crea invariancias:** FO-03, TD-01, IS-06 y FN-02 son la misma operación en cuatro componentes.
5. **La falla es dato en toda escala:** TR-09 (un intento), TD-03 (una ronda) e IS-05 (una teoría) son un mismo ciclo: medir, ubicar el componente, cambiar de operación.
6. **El MGT se aplica a sí mismo:** IS-06, IS-08 e IS-09 explicaron las fallas de nuestras propias pruebas.
7. **Generar, no ajustar:** IS-06, FF-01 y FF-02 son una sola exigencia vista desde la medición, la forma final y la predicción: la forma nueva produce a las anteriores con pocos grados de libertad, y por eso predice.
8. **Desenfocar para reconciliar:** IS-11, TR-11 y TR-12 son una sola operación: el extremo y el cero desenfocan la distinción que separa los terrenos, y lo que queda es la forma compartida. Inferida.

## Entradas nuevas de la v0.8 (2026-12-15)

Vienen de la formulación del MGT que Dan explicó el 15 de diciembre. Todas son **inferidas**: deducidas del modelo, sin evidencia de pruebas todavía.

| Id | Componente | Rasgo del problema | Aplica si | Jaula si | Visto en |
| --- | --- | --- | --- | --- | --- |
| IS-10 | Isología | Una forma se construye con operadores sobre variables con unidad | Siempre que hay un árbol | Se verifican las unidades y no el sentido en el foco | Formulación de Dan (inferida) |
| IS-11 | Isología | Hay formas conocidas que valen en terrenos distintos | La forma nueva se puede llevar a cada extremo | Se ajusta la forma para que salgan las conocidas sin otra razón | Formulación de Dan (inferida) |
| TR-10 | Transformación | Una forma inicial no liga directo con el foco, o una forma final se usa como simple | Existe el MGT que la produce | La forma interna no dice qué es en el foco | E = mc² como MGT anidado (Dan) |
| TR-11 | Transformación | Una forma vale en un terreno y no en otro | La forma que distingue los terrenos se puede llevar a 0 o a ∞ | El extremo no corresponde con ningún terreno medido | Límites c → ∞ y ħ → 0 (llamada) |
| TR-12 | Transformación | Dos formas chocan sobre el mismo foco | Las dos se pueden escribir como "… = 0" | El cero compartido lo anula cualquier forma | A = 0 = B (Dan) |

## Lecturas del MGT (Dan, 2026-12-15)

Ejemplos con los que Dan explicó el modelo. Viven aquí, no en el texto del MGT, porque el MGT es general.

| Lectura | Foco | Formas iniciales | Isologías iniciales | Transformador | Transformación | Isología final | Forma final | Fin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Método científico | Una pregunta | Hipótesis | Qué observa cada término de la hipótesis | Científico | Método científico | La evidencia corresponde con la tesis | Tesis | Responder la pregunta |
| Ingeniería | Situación actual | Desafío | Qué es cada parte del desafío en la situación | Ingeniero | Ingeniería | La solución cumple el objetivo | Solución (dis-olver, desenfocar el desafío) | El objetivo |
| v = d/t | El objeto que se mueve | d y t, interdependientes | "d = …", "t = …" | El operador de división | Dividir | El signo igual | v, que resignifica d y t | (sin fin: lo que conserva la ley) |
| E = mc² | Un cuerpo | m y c² | Qué es m y qué es c en el cuerpo | El operador de multiplicar | Multiplicar | El signo igual | E | (sin fin) |
| c² dentro de E = mc² | La luz | c | "c = …" | El operador de cuadrado | Elevar al cuadrado | El signo igual | c², forma inicial del MGT de E | (sin fin) |
| Un dato que viaja | La temperatura de un río | Moléculas → registro → base de datos → servicio → gráfica → idea | Cada paso conserva la temperatura | Sensor, capturista, programa, persona | Medir, capturar, servir, graficar, leer | Cada salida corresponde con la siguiente entrada | La idea en una mente | Saber la temperatura |

- **Escala:** pasar una idea a papel es una transformación de lejos y miles al enfocar (cuerpo, músculos, moléculas).
- **Cero e infinito:** igualar a cero desenfoca y partir del cero enfoca; A = 0 = B como vía de reconciliar. Hipótesis abierta de Dan: cero e infinito son extremos de la misma no-dualidad, y tender a infinito también podría reconciliar. Referencias que surgieron en la llamada: límites c → ∞ y ħ → 0, seguridad asintótica, esfera de Riemann, dualidad T.

## Hipótesis del análisis de fórmulas históricas (2026-12-15)

Salen de leer quince fórmulas conocidas con el MGT (pruebas/analisis/formulas.md). Todas son **inferidas** y descriptivas: se probarán con problemas nuevos antes de contar como evidencia.

| Id | Componente | Hipótesis | Cómo se probaría |
| --- | --- | --- | --- |
| HF-1 | Isología | Las constantes con unidad hacen de isología hecha forma: convierten una unidad en otra, no son del foco | Ver si tratar una constante como isología ayuda a construir la forma con menos intentos |
| HF-2 | Transformación | Una forma nueva reconcilia a la vieja llevando algo a un extremo, y en los casos vistos cada infinito se escribe como el cero de una inversa | Buscar un caso histórico que necesite el infinito y no se pueda escribir con un cero (Q1) |
| HF-3 | Transformación | La frontera entre dos terrenos está donde dos términos valen lo mismo (cociente = 1); ese cociente llevado a 0 o a ∞ da cada terreno | En un problema con dos regímenes, ver si buscar el cociente = 1 encuentra la frontera |
| HF-4 | Forma final | En una ecuación diferencial la forma final es una tasa: el transformador de otro MGT | Problemas con datos en el tiempo donde la respuesta sea una regla de cambio |
| HF-5 | Isología final | Las verdades sin datos (geometría, identidades) encajan como isología demostrada, sin transformador; leerlas como transformación es forzado | Problemas de demostración junto a problemas con datos |
| HF-6 | Transformador | El MGT describe igual de bien una ley sin mecanismo que una con mecanismo: describir no distingue entre explicar y ajustar | Comparar con el control en problemas cuya forma conocida no tiene mecanismo |
| HF-7 | Transformación | Completar con el extremo (definir el valor en 0·∞) es una operación de rutina, no excepcional | Problemas donde la regla falla en un punto y la respuesta exige definirlo |
| HF-8 | Isología final | Igualar a cero convierte la igualdad en una pregunta por sus raíces, y cada raíz puede ser un terreno | Problemas con varias soluciones donde cada una corresponda a un estado medido |
| HF-9 | Transformación | Llevar al extremo también descubre: puede producir una forma nueva y no solo recuperar una vieja | Problemas cuyo límite define una constante o forma que no estaba |

**Dónde el MGT queda corto:** pide que el igual se cumpla con los datos, y la matemática pura lo cumple con una demostración; pide formas iniciales y una final, y varias leyes son isologías sin dirección (PV = nRT). Son huecos del texto, no de las fórmulas.

## Pérdidas y recuperaciones (2026-12-15)

Idea de Dan: si se detecta cómo se pierde una forma, se podría saber cómo recuperarla; y las formas perdidas o no descubiertas son las que podrían reconciliar a otras. Todo lo de esta sección es **inferido**: se prueba antes de contar como evidencia.

### Catálogo

Dan (15 dic): "me gustaría que registráramos en qué transformaciones y de qué formas se pierde información, para que cuándo así fuera, al menos tuviéramos caminos para intentar recuperarla." Cada sistema registra sus pérdidas en su archivo, con cómo se recupera cada una (correspondencias/matematica/{aritmetica, algebra, calculo, algebra-lineal, conjuntos}.md y correspondencias/logica/sistema.md). Este catálogo junta las clases que se repiten.

Cada fila: cómo pierde información una transformación, qué se pierde, cómo se suele recuperar y dónde aparece la misma pérdida en otros sistemas.

| Id | Cómo se pierde | Qué se pierde | Cómo se recupera | En otros sistemas |
| --- | --- | --- | --- | --- |
| PR-1 | Llevar al límite (una forma a 0 o a ∞) | Los términos que esa forma sostenía | Expandir alrededor del límite: los términos vuelven como correcciones de orden creciente | Cálculo: el límite; conjuntos: ω, el lugar después de todos los naturales |
| PR-2 | Sumar o promediar | Las partes y cómo se repartían | Otra medición independiente de las partes, o de otra combinación de ellas | Aritmética: la suma (Q8); conjuntos: la unión (la de Jevons, 1864; la de Boole y la de Cantor eran solo para clases disjuntas, precisado el 16 dic); lógica: o |
| PR-3 | Elevar al cuadrado, tomar valor absoluto o módulo | El signo o la fase | El contexto: una condición de frontera, la continuidad o una medición de fase | Álgebra: elevar al cuadrado da soluciones ajenas; complejos: el módulo pierde la fase |
| PR-4 | Redondear o discretizar | Lo que cae dentro de un paso | Medir con un paso más fino | Aritmética: la división entera pierde el resto; conjuntos: el cociente |
| PR-5 | Proyectar a menos dimensiones | Las coordenadas que se aplanan | Otras proyecciones desde ángulos distintos | Álgebra lineal: la proyección y su núcleo; conjuntos: proyectar A × B |
| PR-6 | Igualar a cero | Qué lado era cuál: la dirección de la igualdad | El fin y el foco, que dicen qué es causa y qué es efecto | Álgebra: pasar todos los términos a un lado, como en F − ma = 0 |
| PR-7 | Desenfocar (juntar grupos) | La distinción entre los grupos | Enfocar de nuevo con una medición que los separe (IS-07) | Conjuntos: el cociente por una equivalencia; aritmética: contar junta las unidades |
| PR-8 | Una ley de conservación que no cuadra | Una forma que se lleva la parte que falta | Postular la forma con su unidad y predecir dónde medirla | Física: Pauli y Le Verrier (casos de abajo) |
| PR-9 | Formar un conjunto | El orden y las repeticiones | Par ordenado o multiconjunto (conjuntos.md) | Aritmética: la suma conmuta; lógica: y y o conmutan; conjuntos: ordinal y cardinal |
| PR-10 | Mandar varias formas iniciales a la misma final: unir, una función no inyectiva, derivar, las conectivas y y o | Cuál forma inicial era | Marcar el origen antes (unión disjunta, compuerta reversible), o tomar todas las candidatas (núcleo, preimagen, + C) y elegir con una condición de fuera | Aritmética: 2 + 3 y 1 + 4 dan 5; álgebra: x²; cálculo: derivar (+ C); álgebra lineal: el núcleo; lógica: y, o; conjuntos: la unión y la imagen |
| PR-11 | Pasar al tamaño: contar, cardinalidad, de ordinal a cardinal | Todo menos el tamaño, incluido el orden | No se recupera desde el tamaño: hay que volver a las formas, o guardar antes el orden (el ordinal) | Aritmética: contar; álgebra lineal: la dimensión; conjuntos: el cardinal y el paso de ordinal a cardinal |
| PR-12 | Borrar toda distinción: multiplicar por cero, la matriz cero, explosión lógica | Todo | No se recupera desde la forma final: hay que volver al paso anterior | Aritmética: multiplicar por 0; álgebra lineal: la matriz cero (un determinante cero solo pierde el núcleo, PR-10; precisado el 16 dic); lógica: la explosión |
| PR-13 | Llegar a una forma indeterminada (0/0, 0 · ∞) | El camino por el que se llegó | Guardar el camino: L'Hôpital, o los hiperreales, donde cada infinitesimal conserva quién es (calculo.md) | Cálculo: L'Hôpital y los hiperreales; esfera de Riemann: 0/0 e ∞/∞ sin valor |
| PR-14 | Compactar con un solo punto al infinito: la esfera de Riemann | El signo de ∞ (+∞ y −∞ son el mismo punto) y el lado por el que se llega a 0 | Guardar la dirección de acercamiento: por la derecha 1/x tiende a +∞ y por la izquierda a −∞ (límites laterales, 0⁺ y 0⁻) | Recta real extendida: guarda ±∞ pero no ±0; IEEE 754: guarda los dos, y su −0 es lo que queda de un negativo demasiado pequeño, "approaching 0 from below" (Wikipedia, "Signed zero") |

### Tres caminos para recuperar

Lo que se repite entre sistemas (inferido):

1. **Invertir,** cuando la transformación conserva: negar otra vez, complementar otra vez, la inversa de una biyección o de una matriz invertible.
2. **Guardar antes lo que la transformación descarta:** el origen (unión disjunta), el orden (par ordenado, ordinal), el camino (hiperreales) y las entradas (compuerta de Toffoli). Bennett (1973) lo hizo general: cualquier cómputo se vuelve reversible si guarda todos sus resultados intermedios y después se deshace de ellos recorriendo los pasos al revés. Landauer (1961) muestra por qué importa: borrar un bit cuesta al menos kT ln 2 de energía. Dan (16 dic) preguntó si el orden de los ordinales "podría ser una forma de recuperar información": sí, si se guarda antes de perderlo (IN-04).
3. **Cuando ya se perdió, tomar todas las candidatas y elegir con algo de fuera:** la preimagen, el núcleo, la constante de integración o las soluciones ajenas, y elegir con el fin, una condición de frontera u otra medición (IN-02). El teorema chino del resto es el ejemplo más antiguo con solución conocida: cada resto deja infinitas candidatas, y los restos entre otros módulos eligen una (correspondencias/resumen.md, 16 dic).

### Consideración a probar

**IN-01 Recuperar lo perdido** · dos formas chocan, o una conservación no cuadra · buscar qué transformación de la cadena perdió información, nombrar qué perdió (catálogo de arriba) y recuperarlo con la forma que la recupera · encierra si se agrega una forma que no predice nada medible (TR-01) o si lo perdido no tiene isología con el foco. Inferida.

**IN-02 Ingeniería inversa de las pérdidas** · se necesita la información que se perdió y no hay forma de saber cuál fue · el MGT no puede saber solo qué se perdió, pero sí qué transformaciones pierden información: listar las de la cadena que pierden (catálogo de arriba y modelo/correspondencias/matematica/aritmetica.md), proponer para cada una la forma que la reformaría, y probar esos caminos contra los datos · encierra si se acepta un camino que solo cuadra con lo ya medido. Idea de Dan (15 dic): "lo que el MGT puede es conocer de qué formas o transformaciones se pierde información, y de esa manera probar caminos con ingeniería inversa". A probar.

En álgebra esto tiene forma exacta: lo que pierde un homomorfismo es su núcleo, y todas las formas iniciales posibles son una de ellas más el núcleo (correspondencias/matematica/algebra.md). Las soluciones ajenas al elevar al cuadrado y las perdidas al dividir entre una expresión que puede valer cero son el mismo patrón.

**IN-03 Estudiar lo que deja el hueco** · se busca una forma que falta y ninguna de las formas disponibles la llena · estudiar las transformaciones que dejan el hueco hasta decir por qué falta, y tomar eso como la forma nueva (Galois con la quíntica, correspondencias/matematica/algebra.md) · encierra si se declara imposible sin demostrarlo, o si la búsqueda se abandona antes de saber por qué falta. Inferida, a probar.

**IN-04 Transformar sin perder** · una transformación pierde información que después hará falta · cargar lo que se perdería junto con la forma final, como las compuertas reversibles cargan sus entradas (Toffoli, 1980; correspondencias/logica/sistema.md) · encierra si lo cargado crece sin fin o tapa la forma final. Inferida, a probar.

### Casos históricos candidatos para una prueba de "descubrir la forma que falta"

No son evidencia: son problemas de solución conocida que podrían servir para probar IN-01, con el riesgo de que el resolutor los recuerde (P37).

| Caso | Qué no cuadraba | Forma recuperada |
| --- | --- | --- |
| Neutrino (Pauli, 1930) | La energía de la desintegración beta no se conservaba | Una partícula neutra y ligera que se lleva la energía (PR-8) |
| Neptuno (Le Verrier y Adams, 1846) | La órbita de Urano se desviaba de lo calculado | Un planeta más allá, con su posición predicha (PR-8) |
| Corriente de desplazamiento (Maxwell, 1861–1865) | La ley de Ampère no conservaba la carga con campos que cambian | Un término nuevo que completa la ecuación y predice ondas (PR-1, PR-8) |
| Principio de Landauer (1961) | Borrar información parecía no costar nada | Borrar un bit cuesta al menos kT ln 2 de energía: la información perdida pasa al entorno como entropía |
| Raíces de la cúbica (Cardano, 1545; Bombelli, 1572) | La fórmula de x³ = 15x + 4 pasaba por √−121 aunque la raíz real, 4, existía | Los complejos: ∛(2 + 11i) + ∛(2 − 11i) = (2 + i) + (2 − i) = 4 |
| Ceres (Piazzi, 1801; Gauss, 1801) | Se perdió detrás del Sol con pocas observaciones | Su órbita, reformada con mínimos cuadrados: la encontraron donde Gauss dijo (correspondencias/matematica/algebra-lineal.md) |
| Infinitesimales (Newton, fluxiones, 1665–1666, y "razones primeras y últimas", 1687; Leibniz, 1684; Berkeley, 1734; Cauchy, 1821; Weierstrass, década de 1860; Robinson, 1961) | Newton y Leibniz los usaban sin definirlos: a veces valían algo y a veces cero, y Berkeley lo criticó. Cauchy los volvió variables con límite cero, y el límite ε-δ de Weierstrass los eliminó: trabaja solo con números finitos y deja el ∞ fuera del número, así que no reconcilia el 0 con el ∞. Las formas indeterminadas (0/0, ∞/∞, 0 · ∞) quedan sin valor propio: su valor depende del camino. La esfera de Riemann sí relaciona 0 e ∞, por inversión | El análisis no estándar los devolvió con otra forma: cada infinito es el recíproco de un infinitesimal, y cada infinitesimal conserva quién es, así que ε/ε vale 1 (correspondencias/matematica/calculo.md, sección 4) |
| Paradoja de la información (Hawking, 1976) | La cuántica conserva la información y un agujero negro parece borrarla | Sin resolver: caso abierto entre gravedad y cuántica |

## Precedentes del fondo sin forma (2026-12-16)

Dan preguntó si alguien ya propuso un fondo sin forma del que emergen las formas, o que 0 e ∞ correspondan a algo así, y si esos candidatos tienen propiedades y forma o son correspondencias al fondo sin forma. La columna "¿Forma o fondo?" es mi lectura, inferida. La columna "Qué le atribuye" es lo que dice la fuente, verificado el 16 dic con los textos (tabla siguiente): nadie lo deja sin ninguna determinación y aun así lo hace fondo.

| Quién | Qué propone | Qué le atribuye | ¿Forma o fondo? | Parecido con el MGT | Diferencia |
| --- | --- | --- | --- | --- | --- |
| Anaximandro, siglo VI a. C. | El ápeiron, lo ilimitado: de él se separan los opuestos, como lo caliente y lo frío, y a él vuelven | Ilimitado, eterno, sin edad, inmortal, indestructible; contiene y gobierna todo (Aristóteles, Hipólito) | Fondo por lo ilimitado, pero con propiedades | Una fuente que no es ninguno de los opuestos | Es cosmología, no matemáticas |
| Nicolás de Cusa, 1440 | En lo absolutamente máximo coinciden el máximo y el mínimo; un círculo de radio infinito tiene por circunferencia una recta | Uno, infinito, todo lo que puede ser; envuelve todo lo creado. Empieza negando, pero dice que se capta "incomprensiblemente" | Fondo puesto en Dios, con propiedades | Los extremos coinciden en un infinito | Su fondo es el máximo, no algo que no es ni 0 ni ∞ |
| Hegel, 1812 | El ser puro, por ser indeterminado, es igual a la nada pura; su unidad es el devenir | Ninguna: "sin ninguna determinación ulterior"; pero el ser puro es el comienzo, no un fondo, y pasa de inmediato a la nada y al devenir | Ninguno tiene propiedades, pero son dos y no son fondo | Una dualidad sin forma de la que sale el movimiento | No hay un fondo detrás del ser y la nada |
| Cantor, 1883 y 1899 | Lo Absoluto no admite determinación; la colección de todos los ordinales es una multiplicidad inconsistente | "No admite ningún tipo de determinación"; solo se reconoce, nunca se conoce; pero lo llama absoluto, infinito y "en Dios" | Fondo para Cantor; las matemáticas lo volvieron forma: la clase propia, con reglas | Contiene todas las formas sin ser una | Está arriba de todos los infinitos, y el 0 no participa |
| Peirce, 1898 | Una nada germinal, un "pure zero" anterior a todo, de pura posibilidad | Aún no nacido; contiene el universo en germen; posibilidad indefinida e ilimitada | Fondo con propiedades | Muy cerca del 0 potencial de Dan, y lo llama cero | Para Peirce ese cero es el fondo; para Dan, no. Solo lo leí citado, no en el texto original |
| Spencer-Brown, 1969 | Un universo nace cuando se separa un espacio; el estado no marcado es el vacío | El estado no marcado es uno de los dos valores primitivos | El espacio antes del corte, fondo; el estado no marcado, forma: es uno de los dos valores del cálculo | Distinguir es enfocar (Dan) | Su vacío es un valor, no lo que está fuera de los valores |
| Kauffman, sobre Spencer-Brown | La marca que se reingresa en sí misma oscila, y se parece a i, porque i = −1/i | Oscila entre los dos valores | Forma | La tercera dualidad de Dan, la de i, como autorreferencia | Es una analogía, no una igualdad |
| Lawvere, 1991; nLab | En el caso mínimo de un nivel, Lawvere llama al objeto terminal "pure Being" y al inicial "non Being" (en conjuntos, el punto y ∅); leerlos como el ser y la nada de Hegel, con el devenir entre ellos (∅ → X → *), es del nLab | Las de objeto inicial y terminal | Forma: dos objetos con propiedades | Una dualidad formal entre la que cabe todo objeto | Los polos son ∅ y el punto, no 0 e ∞ |
| Badiou, 1988 | La matemática es la ontología; el vacío, el conjunto vacío, es lo único que se presupone para construir los números | Las de ∅ | Forma: ∅ tiene propiedades | Todo sale de un vacío | Su vacío es una forma; el 0 de Dan no es vacío |
| Rotman, 1987 | El cero es un metasigno, el signo de la ausencia de otros signos, y un origen | Ser signo y origen | Forma | El cero no es vacío | No lo hace potencial de todos los números |
| Aristóteles | Infinito potencial, un proceso que sigue, e infinito actual, el proceso completo, que rechazó | Seguir sin terminar | Formas | Potencial y realización | Su potencial es el ∞ como proceso; en Dan, el potencial es el 0 |
| Tewari, 2023 | El cero como śūnya y pūrṇa, vacío y plenitud, y como no dualidad | Vacío y plenitud a la vez | Fondo | 0 e ∞ como una pareja | La influencia histórica de la vacuidad en el cero es especulativa: no hay consenso |

No encontré ningún trabajo que compare el gzhi del Dzogchen con las matemáticas. Priest formaliza el tetralema de Nāgārjuna con una lógica paraconsistente, sin 0 ni ∞.

**Lo que muestra:**

1. **Se ha propuesto un fondo del que salen las formas, pero casi siempre con propiedades.** Anaximandro, Cusa y Peirce lo describen con atributos: eterno, uno, infinito, germen del universo. Corrijo dos cosas que dije el 16 dic: el ápeiron sí tiene propiedades, y tampoco Hegel y Cantor son casos limpios. Hegel deja el ser puro sin determinación, pero no lo pone como fondo; Cantor niega toda determinación y aun lo llama absoluto. Ver la tabla siguiente. Ninguna rama de las matemáticas toma el fondo como concepto de trabajo.
2. **Dentro de las matemáticas, todo candidato tiene propiedades, y por eso es forma:** la clase propia, el estado no marcado, ∅ y la pareja de Lawvere. Cuando las matemáticas tocan el fondo, lo vuelven forma con reglas (H13, Q18).
3. **No encontré precedente para lo propio de Dan:** el 0 como potencial y el ∞ como realización, dos formas duales que no son el fondo, y multiplicar por 0 o por ∞ como devolver una forma a su potencial o realizarla. Lo más cercano es Peirce, que llama cero al potencial pero lo hace fondo. No encontrarlo no prueba que no exista.

### Quién lo deja sin determinar (verificado con los textos, 16 dic)

Criterio estricto: llamarlo uno, bueno, causa, infinito o madre cuenta como propiedad.

| Quién | Lo que dice el texto | Veredicto |
| --- | --- | --- |
| Hegel, *Ciencia de la lógica* (1812), §§132–134 | "Ser, puro ser, sin ninguna determinación ulterior… es de hecho nada"; "su verdad es el devenir" | Sin determinación, pero no es fondo: es el comienzo, y no hay nada detrás del ser y la nada |
| Cantor, 1883 y 1899 | Lo Absoluto "no admite ningún tipo de determinación"; "solo se reconoce, nunca se conoce" | Niega la determinación y lo nombra absoluto, infinito, en Dios |
| Plotino, *Enéadas* V.5.6, VI.9.3 | Lo Uno "no es ninguna de todas las cosas… sin forma"; el nombre "Uno" solo niega la pluralidad; llamarlo causa dice algo de nosotros, no de él | Niega todo y lo llama Uno y Bien |
| Pseudo-Dionisio, *Teología mística* 5 | "Está más allá de toda afirmación… y más allá de toda negación" | Niega hasta la negación, y en la misma frase lo llama causa de todo. El más cercano |
| Eckhart, sermones 2 y 48 | La Deidad, "sin modo ni propiedades"; el fondo, "el desierto silencioso" sin distinción | Sin propiedades, pero uno, simple, desierto |
| Böhme, Ungrund | "Una nada indescriptible", en la que surge una voluntad y un deseo de manifestarse | Nada, con voluntad y deseo. Solo leído en fuentes secundarias |
| Schelling, *Sobre la libertad* (1809) | El Ungrund como "indiferencia absoluta", sin otro predicado que no tenerlo | Nombra la falta de predicado como predicado. Texto exacto sin verificar |
| *Daodejing* 1, 14, 25, 40 | Sin nombre es el origen; "la forma de lo sin forma"; "lo llamo Grande", "madre de todo" | Sin nombre, y aun madre y grande |
| Nāgārjuna, MMK 13.8, 22.11, 24.18 | Quien toma la vacuidad como una vista "es incurable"; no se afirma "todo es vacío" ni lo contrario | No hay fondo: la vacuidad no es una realidad primordial y es vacía ella misma |
| Dzogchen, el gzhi | Esencia vacía (ka dag), naturaleza luminosa (lhun grub), energía (thugs rje); en él "no se hallan existir y no existir" | Tres aspectos positivos, más allá de los extremos |
| Ein Sof (Zohar) | "Sin forma y sin semejanza"; prohibido darle forma o nombre | Sin atributos, pero su nombre significa sin fin |
| Heidegger, "¿Qué es metafísica?" (1929) | De la nada viene todo ente en cuanto ente; el ser y la nada se pertenecen | La nada no es ente, pero es origen |

**Lo que muestra:** nadie que pone un fondo lo deja sin ninguna determinación: al nombrarlo le da al menos una (uno, causa, madre, absoluto). Los dos que no le dan ninguna, Hegel y Nāgārjuna, tampoco ponen un fondo. Coincide con la observación de Dan: nombrar el fondo ya lo conforma. En el MGT, el fondo queda fuera de la tabla por esto.

### Qué pasó con estas teorías al formalizarse (16 dic)

**Dan (16 dic):** "Formalizar hace que se desvirtúe por completo porque al formalizarlo se conforma una forma no? Por eso 'formalizar'." La etimología lo confirma: *formal* viene del latín *formalis*, de *forma*; *formalize*, desde 1590, y "dar forma", desde 1640 (Etymonline).

| Teoría | Qué se formalizó, quién y cuándo | Qué se ganó y qué se perdió |
| --- | --- | --- |
| Ápeiron | Aristóteles lo leyó como principio distinto de los opuestos y el infinito solo como potencial, como materia. No hubo formalización matemática | Se volvió materia que espera forma; se perdió que gobierna. La lectura del infinito como materia la cito de memoria |
| Coincidencia de opuestos, Cusa | Kepler (1604) y Desargues (1639) formalizaron el punto al infinito de la geometría proyectiva. Cantor citó a Cusa y llamó a su Absoluto el máximo absoluto de Cusa | La recta que es círculo se volvió un punto con el que se calcula. La coincidencia quedó como convención, no como algo que supera los opuestos. No verifiqué que Cusa influyera en Kepler o Desargues |
| Nada germinal, Peirce | Se formalizaron su continuo (modelo de F. Vargas, reportado por Zalamea) y sus gráficos existenciales, donde la hoja en blanco vale "verdad" | La nada germinal misma no se formalizó: lo formalizado fue el continuo y la hoja |
| Ser y nada, Hegel | Priest (1989) propone una lógica paraconsistente; Lawvere (1991, 1996) modela la unidad de opuestos con funtores adjuntos; Solomon (1983) dice que no se puede | Las versiones formales son estructuras quietas: falta el devenir, que en Hegel es la verdad del ser y la nada |
| Absoluto, Cantor | Von Neumann y NBG: las clases propias. Lévy (1960) y Montague: los principios de reflexión, según los cuales ninguna fórmula distingue a V, la clase de todo, de un conjunto V_α | Se dejó la teología; sobrevivió lo inconocible como teorema: no se puede caracterizar V. Se usa para justificar cardinales grandes |

**Lo que muestra:** cada formalización tomó un sustituto determinado del fondo (la materia, el punto al infinito, la clase propia, ∅, el estado no marcado) y no el fondo. El caso de Cantor es el más útil para el MGT: lo único que se conservó del fondo es una prueba de que ninguna forma lo alcanza (reflexión). Lo dicen también Hegel (el entendimiento fija determinaciones, *Enciclopedia* §80), Spencer-Brown ("no se puede indicar sin trazar una distinción") y Kauffman (escribir "no marcado" dentro de la marca vacía ya la llena).

### ¿Sostuvieron su fondo o produjeron dualidades? (16 dic)

| Quién | La dualidad que sigue al fondo | ¿Sale del fondo o nace con él? |
| --- | --- | --- |
| Anaximandro | Lo caliente y lo frío se separan de lo eterno y se pagan justicia | Sale; el ápeiron sigue sin límite |
| Platón, doctrinas no escritas | Lo Uno y la Díada indefinida, lo grande y lo pequeño (Aristóteles, *Met.* 987b) | En disputa: unos la derivan de lo Uno, otros la hacen original |
| Plotino | Lo otro que lo Uno vuelve hacia él y se hace Intelecto: sujeto y objeto | Sale; lo Uno no cambia |
| Pseudo-Dionisio | Proceder y retornar; la unidad y los muchos nombres | Sale |
| Eckhart | Dios, que obra, y la Deidad, que no obra | Sale; el retorno va "al fondo" |
| Böhme | Dos voluntades, fuego y luz: "dos principios, aunque solo hay uno" (*Seis puntos* I.1, 37) | Sale, por voluntad y deseo |
| Schelling, 1809 | Fondo y existencia; "el Ungrund mismo se divide" (SW VII 408) | Sale; el Ungrund es su indiferencia |
| Hegel | Ser y nada dan el devenir, y cada etapa abre otra oposición: cualidad y cantidad, esencia y apariencia | Dentro: las dualidades son el movimiento mismo |
| Cantor | Lo transfinito, que se determina, y lo Absoluto, que no | Lo Absoluto queda; la división es sobre qué puede ser conjunto |
| *Daodejing* 42 | "El Dao produjo el uno, el uno el dos, el dos el tres, el tres todas las cosas"; el dos, yin y yang (Legge) | Sale, por pasos |
| Nāgārjuna | Dos verdades, la convencional y la última (MMK 24.8), y aun así "no hay diferencia" entre samsara y nirvana (25.19) | Ninguna de las dos: no hay fondo |
| Dzogchen, *Oración de Kuntuzangpo* | "Una base, dos caminos y dos frutos": conciencia y no conciencia, nirvana y samsara | Salen como despliegue; la base está "más allá de los nombres" |
| Cábala | Ein Sof y las sefirot que emanan; en Luria, el tzimtzum deja un espacio vacío | Salen |
| Spencer-Brown | Marcado y no marcado: "no se puede indicar sin trazar una distinción" | Nacen juntos, en el mismo acto |

**Lo que muestra:** casi nadie sostiene el fondo solo. Lo primero que sale de él es una dualidad, casi siempre por voluntad, deseo u otredad, y después la dualidad produce las demás. Es el foco del MGT tal como lo describe Dan: "Mediante una dualidad que emerge del fondo, emergen dos formas opuestas interdependientes". Hegel pone las dualidades dentro del fondo; Spencer-Brown las hace nacer con la primera distinción; Nāgārjuna no pone fondo.

### Lo que no se pudo verificar (16 dic)

- **Aristóteles, verificado:** "lo infinito es la materia de la completitud de la magnitud, y lo que es un todo en potencia, no en acto" (*Física* III.6, 207a21–26). Sin verificar solo la numeración Bekker de otras dos frases.
- **Böhme, verificado** en la traducción de Earle (1920) de *Seis puntos teosóficos*: el Ungrund es "una nada eterna", "como un ojo que ve", "una voluntad". Falta *Von der Gnadenwahl*.
- **Schelling, a medias:** encontré en alemán, citado en un artículo, que el Ungrund "solo puede designarse como la absoluta indiferencia" de fondo y existencia (SW VII 406). En la misma página lo llama „Urgrund oder vielmehr Ungrund" (citado textual por Baab, *MThZ* 67, 2016). La frase de que no tiene otro predicado que no tenerlo solo la encontré en una traducción al lituano. Para verificarla hace falta leer SW VII 406–408 en alemán: el texto está en Zeno.org y en la primera edición de 1809 escaneada por la Biblioteca de Karlsruhe, que este entorno no me dejó abrir completas.

### Nombrar el fondo produce una dualidad (Dan, 16 dic)

Dan: "al nombrarlo se produce una dualidad". Hipótesis de Dan; las fuentes muestran que dos tradiciones lo vieron y lo trataron de forma opuesta:

- **Hegel lo acepta como motor.** „Seyn, reines Seyn, – ohne alle weitere Bestimmung"; „Das reine Seyn und das reine Nichts ist also dasselbe"; su verdad es „diese Bewegung des unmittelbaren Verschwindens des einen in dem andern; das Werden" (*Wissenschaft der Logik*, libro I). El ser puro produce la dualidad ser y nada, y de ahí sale el devenir.
- **Nāgārjuna lo niega.** MMK 13.8, en la traducción de Garfield: "For whomever emptiness is a view / That one has accomplished nothing". "Incurable" es la palabra de Thurman y del *Ratnakūṭa-sūtra* que cita Candrakīrti, no de Garfield. Por eso niega las cuatro posiciones: "'Empty' should not be asserted. 'Non-empty' should not be asserted. Neither both nor neither" (MMK 22.11).

### ¿Alguien sostuvo el fondo sin nombrarlo?

En una teoría, nadie que hayamos encontrado. Quienes se acercan lo hacen callando, negando el nombre o advirtiendo que el nombre no es eso:

| Quién | Lo que dice (verificado) | Qué hace con el nombre |
| --- | --- | --- |
| *Daodejing* 1 | 道可道，非常道。名可名，非常名: "The Tao that can be told of / Is not the Absolute Tao" (Lin Yutang) | Nombra y advierte que el nombre no es eso |
| Vimalakīrti, cap. 9 | "kept his silence, saying nothing at all"; Mañjuśrī: "Here there is no use for syllables, sounds, and ideas" (Thurman) | Calla |
| Pseudo-Dionisio, *Teología mística* 5 | "It is beyond assertion and denial… it is also beyond every denial" | Niega también la negación |
| Eckhart | La Deidad, "without mode or properties"; el *grunt*, "neither this nor that" (Enciclopedia Stanford) | Nombra con una negación |
| Dzogchen, *gzhi* | Longchenpa: "empty of being a ground"; "beyond words and concepts" (Norbu) | Nombra y vacía el nombre |
| Wittgenstein, *Tractatus* 7 | „Wovon man nicht sprechen kann, darüber muß man schweigen"; 6.522: lo que no se puede decir "makes itself manifest" | Calla |

**Lo que muestra:** todos lo nombran, aunque sea con una negación, salvo los que callan. Callar no deja forma que el MGT pueda usar; es justo el fondo fuera de la tabla. Schelling (1809) llama al fondo *Ungrund*, que se divide en "two exactly equally eternal beginnings" (SW VII 408); que el texto diga que no tiene predicados sigue sin verificar en el original.

Fuentes: Hegel, Projekt Gutenberg https://projekt-gutenberg.org/authors/georg-wilhelm-friedrich-hegel/books/wissenschaft-der-logik/chapter/5 · Garfield https://jaygarfield.org/wp-content/uploads/2016/09/emptiness-and-positionlessness.pdf · Thurman (Columbia) https://columbia.edu/itc/religion/nonduality/classnotes/oct08/nagarjuna_quotes.html · Vimalakīrti https://www.wisdomlib.org/buddhism/book/vimalakirti-nirdesa-sutra/d/doc82459.html · Pseudo-Dionisio https://www.cuke.com/pdf-2013/f/pd-myst-theol.pdf · Eckhart (SEP) https://plato.stanford.edu/ENTRIES/meister-eckhart/ · Daodejing https://pages.ucsd.edu/~dkjordan/chin/Dawderjing.html · Gzhi https://en.wikipedia.org/wiki/Ground_(Dzogchen) · Tractatus https://ruhr-uni-bochum.de/phil-alt/tagungen/wittgenstein/poster/TractatusZitate.pdf y https://academicweb.nd.edu/~jspeaks/courses/2007-8/43904/_HANDOUTS/wittgenstein-value-unsayable.pdf · Schelling (Kabiri) https://journals.library.mun.ca/index.php/kabiri/article/download/3373/2938

### Cómo escribir el fondo (Dan, 16 dic)

Decisión de Dan: "para efectos de nuestras conversaciones le llamemos el fondo, pero para cuando publiquemos, vamos a tener que redactarlo [con] símbolos para no caer en que ese símbolo caiga en el vicio que los anteriores han caído".

**Precedente:** Spencer-Brown, *Laws of Form* (1969). Empieza: "We take as given the idea of a distinction and the idea of an indication" (verificado en citas de Kauffman). Solo se escribe la marca de la distinción; el estado no marcado se representa con el espacio en blanco, "the absence of a Cross". Esto último lo dicen Wikipedia y Kauffman; falta leerlo con sus palabras en el original. Correspondencia nuestra: el estado no marcado es lo más cerca que llegó alguien de escribir el fondo sin darle signo, y aun así recibe un nombre en el texto.

**Dos precisiones sobre lo dicho en el canal:**

- **Hegel y la tríada.** Tesis, antítesis y síntesis no es fórmula de Hegel. La caracterización es de Chalybäus, y el propio Hegel llama al esquema triple, que atribuye a Kant, un "lifeless schema" (*Fenomenología*, Prólogo, §50). Según fuentes secundarias, Fichte fue el primero en usar las tres palabras juntas (*Grundriss*, 1795) y Hegel nunca las usó; falta verificarlo en Fichte. El motor de Hegel es el que está arriba: ser y nada desaparecen uno en el otro, y eso es el devenir.
- **La vacuidad no es un fondo.** MMK 24.18 (Thurman): "Whatever is relativity, we proclaim that emptiness. It is dependent designation". La vacuidad dice que las formas dependen unas de otras, no qué hay detrás. Dan preguntó si la vacuidad es al fondo como el vacío y la totalidad son formas: en Nāgārjuna, vacío y lleno serían formas; la vacuidad no se pone como fondo, porque ponerla sería otra vista (MMK 13.8).

Fuentes: Wikipedia, "Laws of Form": https://en.wikipedia.org/wiki/Laws_of_Form · Kauffman, "Laws of Form": https://homepages.math.uic.edu/~kauffman/Laws.pdf · Hegel, Prólogo de la *Fenomenología*: https://www.marxists.org/reference/archive/hegel/works/ph/phprefac.htm · Wikipedia, "Heinrich Moritz Chalybäus": https://en.wikipedia.org/wiki/Heinrich_Moritz_Chalyb%C3%A4us · Encyclopedia.pub, "Thesis, antithesis, synthesis": https://encyclopedia.pub/entry/32030 · Thurman, citas de Nāgārjuna (Columbia): https://columbia.edu/itc/religion/nonduality/classnotes/oct08/nagarjuna_quotes.html

### Principio propuesto por Dan: no definir el fondo (16 dic)

Propuesta de Dan, sin sí todavía para entrar en MGT.md:

> "parte de el MGT creo debería ser no intentar nunca definir a lo que llamamos el fondo, pero no tiene nombre, definición, forma, etc. Y a partir de ahí reconciliar y corresponder formas."
> "lo mejor que podemos hacer sobre lo llamamos fondo es negar o rechazar las dualidades o diferencias."

Y sobre Nāgārjuna: "Creo que una buena definición del fondo podría ser lo que hizo Nāgārjuna. Rechazar el definirlo y más bien reconocer que no se pretende definir."

**La negación que encaja.** La lógica india distingue dos negaciones. La *paryudāsa* excluye y afirma otra cosa ("bebe algo que no es agua"). La *prasajya* solo niega, sin afirmar nada más ("no hay bebida"). La distinción viene de la Mīmāṃsā y se asocia al Madhyamaka. Matiz: no todas las negaciones de Nāgārjuna son *prasajya*, pero negar todas las alternativas del tetralema sí lo es. Que Bhāviveka la usara explícitamente no lo pude verificar en una fuente accesible.

**El tetralema en lógica formal.** Priest (2010): las cuatro posibilidades (es, no es, ambas, ninguna) tienen sentido en lógicas paraconsistentes como First Degree Entailment, pero en Nāgārjuna "none of these options, or more than one, may hold".

**La negación clásica no sirve aquí.** ¬¬A regresa a A, que es otra vez una forma. La *prasajya* niega sin dejar otra forma en su lugar.

**Cómo se habla sin definir.** MMK 24.10: "vyavahāram anāśritya paramārtho na deśyate", sin apoyarse en lo convencional no se enseña lo último (Ye, 2017). Se habla con formas sabiendo que son formas.

**¿Es Nāgārjuna el único que rechaza definirlo? No del todo.**

| Quién | Qué dice | ¿Pone un fondo? |
| --- | --- | --- |
| Nāgārjuna | Niega las cuatro alternativas y la vacuidad no es un fondo (MMK 24.18) | No |
| Laozi, *Daodejing* 25 | "I do not know its name, and I give it the designation of the Dao" (Legge) | Sí, con un nombre que dice provisional |
| Pseudo-Dionisio, *Teología mística* 5 | "we neither position nor deny it" (Jones, 1999) | Sí: "the all-complete and single cause of all" |
| Sexto Empírico | La suspensión: "we neither deny nor affirm anything" | No habla de un fondo: suspende todo juicio |
| Wittgenstein, *Tractatus* 7 | Callar | No lo nombra |

Lo verificado apoya algo más preciso: varios rechazan definirlo, pero solo algunos tampoco ponen un fondo detrás. En esta tabla son Nāgārjuna y Sexto; Laozi y Dionisio sí lo ponen. Corregido el 16 dic: antes decía que Nāgārjuna era el único. La lista completa, con Candrakīrti, Jayarāśi y Derrida, está en correspondencias/nagarjuna/sistema.md.

Fuentes: Mīmāṃsā y Nāgārjuna, artículo de la Universidad de Bengala del Norte: https://ir.nbu.ac.in/bitstream/123456789/4091/1/Nagarjuna’s%20Reasoning%20With%20Non-Implicative%20Negations.pdf · Tsadra, "Prasajyapratiṣedha": https://commons.tsadra.org/index.php/Prasajyapratiṣedha · Ye (2017), MMK 24.8–24.10: https://fh.pku.edu.cn/docs/2018-11/20181119234424438102.pdf · Legge, *Daodejing* 25 (YellowBridge): https://ns1.yellowbridge.com/onlinelit/daodejing25.php · Pseudo-Dionisio (Wikiquote): https://en.wikiquote.org/wiki/Pseudo-Dionysius_the_Areopagite · Wikipedia, "Epoché": https://en.wikipedia.org/wiki/Epoch%C3%A9 · Priest (2010), "The Logic of the Catuskoti": https://scholarworks.sjsu.edu/comparativephilosophy/vol1/iss2/6

### Principio de Dan: negar la negación no es disolverla (16 dic)

> "No es lo mismo negar la negación que desenfocarla o disolverla. Una conforma, otra desenfoca."

- **Negar la negación** conforma: ¬¬A da A, que es otra vez una forma.
- **Disolver la negación**, quitar la distinción misma, desenfoca: no deja otra forma en su lugar.

En *Laws of Form*, el axioma 2 hace desaparecer las dos marcas, pero devuelve el estado no marcado, que es un valor: conforma (correspondencias/leyes-de-la-forma/sistema.md, sección 4). Propuesta para MGT.md, sin sí todavía.

## Correspondencias a explorar con otras tradiciones (2026-12-16)

No son equivalencias ni evidencia: son lecturas para explorar, y viven aquí, no en el MGT.

**La pregunta de Dan (15 dic):** en qué se diferencian el gzhi del Dzogchen y la vacuidad (śūnyatā) de Nāgārjuna. Él relaciona la vacuidad con el cero ("el cero no es vacío, pero es medio vacuo") y el gzhi con el infinito ("la base de todo, como el infinito, que no es vacuidad pero tampoco tiene forma").

**Lo que dicen las fuentes:**

- **Nāgārjuna (entre 150 y 250 d. C.):** la vacuidad es siempre vacuidad de algo: de existencia propia e independiente (svabhāva). No es una nada ni una realidad primordial, sino "a corrective to a mistaken view of how the world exists", y evita a la vez el extremo de la existencia propia y el del nihilismo (Stanford Encyclopedia, "Nāgārjuna"). Va junto con el surgir dependiente: lo que surge en dependencia carece de existencia propia.
- **Dzogchen:** el gzhi, la base, tiene tres aspectos que Norbu llama "interdependent" e inseparables: la esencia, pureza primordial (ka dag), que es vacuidad; la naturaleza, presencia espontánea (lhun grub), el potencial luminoso; y la compasión o energía (thugs rje), lo que se manifiesta, "the ground of the manifold manifestations". Longchenpa dice que en la base no se hallan opuestos como existir y no existir, y la llama una "base sin base" (Wikipedia, "Ground (Dzogchen)").

**Lectura a explorar (inferida):**

| MGT, hipótesis de Dan | Nāgārjuna | Dzogchen |
| --- | --- | --- |
| Fondo, ni 0 ni ∞ | No postula una base: la vacuidad no es una realidad primordial | El gzhi, "base sin base", que contiene los tres aspectos |
| 0, expresión potencial | La vacuidad como falta de existencia propia, que deja surgir todo en dependencia | La presencia espontánea, el potencial luminoso |
| ∞, realización del potencial | Sin correspondencia clara | La energía que se manifiesta |
| Dos formas opuestas interdependientes | El surgir dependiente; el tetralema niega los extremos | Los tres aspectos, inseparables |

**Lo que muestra y lo que no:**

- La vacuidad de Nāgārjuna coincide con "el cero no es vacío": tampoco es una nada.
- El gzhi no es "no vacuidad": su esencia es la vacuidad, la pureza primordial. Su diferencia con Nāgārjuna está en que el gzhi tiene además naturaleza y energía, y se llama base, aunque sea "sin base".
- El Dzogchen distingue tres aspectos, no dos. Si el 0 y el ∞ corresponden a dos, falta saber qué corresponde al tercero, la pureza primordial: si es el fondo mismo o una forma más.

## Huecos

Lo que las pruebas no han cubierto para que el MGT reconcilie cualquier problema:

1. **Reconciliar:** ninguna prueba pidió construir una forma que recupere dos formas vigentes en sus terrenos (FF-01).
2. **Transferencia:** nadie ha medido si una entrada usada en un problema ayuda en otro distinto.
3. **Variedad:** las pruebas de resolver fueron de matemáticas y combinatoria; datos, organizaciones, biología o física solo aparecen en la Serie 1, con desenlace conocido.
4. **Foco y fin al resolver:** todos los problemas tenían foco y fin fijos; el tetralema y las fuentes contradictorias nunca se probaron.
5. **Agregar una forma:** TR-01 es la operación más necesaria y la de menos evidencia.
6. **Operaciones con un solo caso:** aprovechar la pérdida (TR-05) e invertir la dirección (TR-06).
7. **Sin medición disponible:** todos los problemas tenían clave o verificador.
8. **Cadenas largas:** los problemas se resolvieron en pocos eslabones de MGT.
9. **Descubrir ecuaciones:** ninguna prueba ha pedido construir un árbol de MGT y verificarlo eslabón por eslabón. E5 lo diseña y no ha corrido.
10. **Cero e infinito:** ninguna prueba distingue reconciliar con un cero de reconciliar con el infinito (modelo/preguntas.md, Q1 a Q3).
11. **Igualdades sin dirección y sin datos:** el MGT no dice cómo leer una isología que liga formas sin que una sea la final, ni una que se cumple por demostración (HF-5).

## Fuentes

- Stanford Encyclopedia of Philosophy, "Nāgārjuna": https://plato.stanford.edu/entries/nagarjuna/
- Wikipedia, "Ground (Dzogchen)", con citas de Norbu (2000), Van Schaik (2004), Smith (2016) y Longchenpa: https://en.wikipedia.org/wiki/Ground_(Dzogchen)
- Precedentes del fondo sin forma: Internet Encyclopedia of Philosophy, "Anaximander": https://iep.utm.edu/anaximander/ · Stanford Encyclopedia, "Nicolaus Cusanus": https://plato.stanford.edu/entries/cusanus/ · Hegel, Ciencia de la lógica, "Being": https://www.marxists.org/reference/archive/hegel/works/hl/hl083.htm · Wikipedia, "Absolute infinite": https://en.wikipedia.org/wiki/Absolute_infinite · Peirce citado en Peirce-L: https://mail-archive.com/peirce-l@list.iu.edu/msg00560.html · Wikipedia, "Laws of Form": https://en.wikipedia.org/wiki/Laws_of_Form · Kauffman, "Laws of Form": https://homepages.math.uic.edu/~kauffman/Laws.pdf · nLab, "Aufhebung": https://ncatlab.org/nlab/show/Aufhebung · NDPR, "Being and Event": https://ndpr.nd.edu/news/being-and-event/ · Rotman, "Signifying Nothing": https://web.stanford.edu/class/history34q/readings/Rotman/Rotman_Origins.html · Stanford Encyclopedia, "Infinity": https://plato.stanford.edu/entries/infinity/ · Tewari (2023): https://scholarworks.sjsu.edu/cgi/viewcontent.cgi?article=1569&context=comparativephilosophy · NDPR, "The Fifth Corner of Four": https://ndpr.nd.edu/reviews/the-fifth-corner-of-four-an-essay-on-buddhist-metaphysics-and-the-catuskoti/
- Bennett, "Logical Reversibility of Computation", IBM Journal of Research and Development 17 (1973): https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html
- Doc "MGT: Biblioteca de consideraciones": https://claude.ai/artifact/AEWKgZgvq9aJgYxUh1xDVg (esta copia debe seguirlo)
- mgt/archivo/contexto.md, mgt/archivo/estado.md y mgt/archivo/rescate/ en los archivos del canal
- Doc "MGT v0.5: contexto completo": https://claude.ai/artifact/VZqCDacQFEv4yL7vaWt3mK
- Quién deja el fondo sin determinar y qué pasó al formalizarse (16 dic): Hegel, *Science of Logic*: https://www.marxists.org/reference/archive/hegel/works/hl/hlbeing.htm · Plotino VI.9: https://ccel.org/ccel/plotinus/enneads.vii.ix.html · Plotino V.5.6: https://platonismo.hyperlogos.info/ennead-v-5-6 · Pseudo-Dionisio: https://www.cuke.com/pdf-2013/f/pd-myst-theol.pdf · Stanford Encyclopedia, "Meister Eckhart": https://plato.stanford.edu/entries/meister-eckhart/ · Stanford Encyclopedia, "Schelling": https://plato.stanford.edu/entries/schelling/ · *Daodejing* (Legge): https://www.gutenberg.org/files/216/216.txt · Stanford Encyclopedia, "Nāgārjuna": https://plato.stanford.edu/entries/nagarjuna/ · Wikipedia, "Ground (Dzogchen)": https://en.wikipedia.org/wiki/Ground_(Dzogchen) · Jewish Encyclopedia, "En Sof": https://www.jewishencyclopedia.com/articles/5746-en-sof · Stanford Encyclopedia, "Hegel's Dialectics": https://plato.stanford.edu/entries/hegel-dialectics/ · nLab, "unity of opposites": https://ncatlab.org/nlab/show/unity+of+opposites · Stanford Encyclopedia, "Set Theory": https://plato.stanford.edu/entries/set-theory/ · Welch y Horsten, "Reflecting on Absolute Infinity": https://people.maths.bris.ac.uk/~mapdw/AbsInf-submitted.pdf · Gutschmidt y Carl (2024), Cantor y Cusa: https://link.springer.com/article/10.1007/s11153-023-09897-8 · Etymonline, "formalize": https://www.etymonline.com/es/word/formalize
- Dualidades tras el fondo y verificaciones (16 dic): Stanford Encyclopedia, "Plotinus": https://plato.stanford.edu/entries/plotinus/ · Wikipedia, "Plato's unwritten doctrines": https://en.wikipedia.org/wiki/Plato%27s_unwritten_doctrines · Stanford Encyclopedia, "Pseudo-Dionysius": https://plato.stanford.edu/entries/pseudo-dionysius-areopagite/ · Eckhart, sermón LVI: https://faculty.umb.edu/gary_zabel/Courses/Spinoza/Texts/EckSermLVI.htm · Böhme, *Six Theosophic Points* (Earle, 1920): https://dn711103.ca.archive.org/0/items/cu31924029351644/cu31924029351644.pdf · Schelling citado en MThZ 67 (2016): https://mthz.ub.lmu.de/MThZ/article/download/5134/5397 · *Daodejing* 42 (Legge): https://sacred-texts.com/tao/sbe39/sbe39049.htm · IEP, "Madhyamaka": https://iep.utm.edu/madhyamaka/ · *Oración de Kuntuzangpo*: https://www.lotsawahouse.org/tibetan-masters/rigdzin-godem/prayer-of-kuntuzangpo · Jewish Virtual Library, "Ein Sof": https://www.jewishvirtuallibrary.org/ein-sof · Aristóteles, *Física* III: https://classics.mit.edu/Aristotle/physics.3.iii.html · Kotwick y Pfeiffer: https://www.utsc.utoronto.ca/people/pfeiffer/wp-content/uploads/sites/38/2020/04/Kotwick-Pfeiffer-How-to-think-the-Infinite.pdf
- Cubo de dualidades (16 dic): Lombardo y Mikhailov: https://arxiv.org/pdf/math-ph/0407048 · Baez, "The Binary Octahedral Group": https://golem.ph.utexas.edu/category/2021/12/the_binary_octahedral_group.html · Wolfram, "DirectedInfinity": https://reference.wolframcloud.com/language/ref/DirectedInfinity.html · Shulman, "The Shape of Infinity": https://arxiv.org/pdf/1209.2735 · Kahan (1987), "Branch Cuts": https://homes.cs.washington.edu/~ztatlock/599z-17sp/papers/branch-cuts-kahan-87.pdf
