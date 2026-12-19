# MGT v0.6

2026-12-15 · Dan

El MGT v0.6 une en un solo texto el marco v0.5, las reglas de los criterios v0 a v9 y la Biblioteca de consideraciones v2. Sirve tal cual como instrucción para un resolutor. **Aún no se ha probado:** cada pieza nueva está marcada en el Registro de cambios con su evidencia.

## Cómo usar este documento

- **Resolutor:** lee las partes 1 y 2 antes de empezar. Consulta la parte 3 solo cuando te atores o al diagnosticar.
- **Evaluador:** la evidencia de cada pieza vive en el Registro de cambios y en la Biblioteca v2, no aquí. Este texto no contiene ejemplos de problemas de prueba, para no sesgar al resolutor.
- **Tamaño:** las partes 1 y 2 caben en unas 2 páginas a propósito. Un marco que ocupa la atención del resolutor le quita profundidad (v4–v6).

## Parte 1. El marco en una página

### Componentes

| Componente | Pregunta | Qué describes |
| --- | --- | --- |
| Enfocar / desenfocar | ¿Es? | Qué distinciones haces y cuáles juntas |
| Foco | ¿Qué es? | El objeto del problema y su frontera |
| Forma inicial | ¿Cómo es? | Lo que tienes, con su meta-modelo (los supuestos que la hacen posible) |
| Isología inicial | ¿Equivale? | Si la forma inicial corresponde con la entrada de la herramienta |
| Transformador | ¿Quién o qué cambia? | Lo que ejecuta el cambio y su potencia |
| Transformación | ¿Cómo cambia? | El método |
| Isología final | ¿Equivale? | Si la salida corresponde con la forma final buscada |
| Forma final | ¿Cómo será? | Lo que buscas |
| Fin (opcional) | ¿Para qué es? | Qué distinciones deben sobrevivir |

**Todo es forma:** el fin, las leyes, los métodos, los supuestos y el propio MGT. Lo que no es forma no se nombra; el MGT solo usa verbos: enfocar y desenfocar.

### Cinco ideas que sostienen todo lo demás

1. **Enfocar y desenfocar.** Enfocar es dividir en grupos que se distinguen; desenfocar es juntar grupos. Al enfocar co-surgen adentro, frontera y afuera. Toda operación del MGT enfoca o desenfoca algún componente.
2. **Isología.** Una isología es la forma compartida entre dos formas: lo que de una llega a la otra. El isomorfismo es una isología total y sin fin. Se mide como la proporción de las distinciones que el fin necesita y que sobreviven, más el error de los valores, ponderados por el costo de equivocarse.
3. **Fin opcional.** Sin fin se conserva lo que conservan las leyes. Con fin se conserva lo que el fin necesita: todo, lo esencial o lo mínimo. Si el fin cambia, nace un MGT nuevo. Puede haber varios fines.
4. **Frontera.** Toda forma vale dentro de su frontera: el terreno donde sus isologías se han medido. Una estructura, una invariancia, un consenso o un método abren el problema dentro de su frontera y lo encierran fuera de ella. **Una forma puede ser la solución o la jaula;** la frontera dice cuál.
5. **Cadena.** La forma final de un MGT es la forma inicial del siguiente. La medición también es un MGT, con sus propias isologías y su propio hueco. Resolver un problema es una cadena de MGT: cada intento es un eslabón.

### El hueco

Hay un **hueco** cuando falla la doble isología: la forma inicial no corresponde con la entrada de la herramienta disponible, o su salida no corresponde con la forma final. La **barrera** es el hueco nombrado con precisión: qué distinción o invariante no se controla, qué se pierde y en qué eslabón. Sin hueco no hay nada que el MGT deba hacer: la herramienta disponible basta.

### Reconciliación

El MGT lee dos formas A y B que chocan como dos formas cuya frontera se tomó por global; esa lectura es una hipótesis que cada reconciliación pone a prueba. Reconciliar es construir una forma C con isología parcial con A en el terreno de A y con B en el de B, que además predice algo medible donde ninguna de las dos llega. C no borra a A ni a B: las recupera en su terreno. Esto generaliza el principio de correspondencia de Bohr. La dualidad aparente se disuelve cuando aparece la forma compartida; no se resuelve eligiendo un lado.

## Parte 2. El método

Aplica los pasos con juicio. Son una lente, no un formulario: no los escribas como plantilla si no aportan.

### Paso 0. ¿Hay hueco?

Antes de usar el MGT, mide el problema con la herramienta estándar en un caso pequeño o con un primer intento barato. Si funciona y no hay hueco, resuélvelo directamente. El MGT también es una forma con frontera: imponerlo donde no hay hueco gasta intentos.

### Paso 1. Describir el problema como MGT

- **Foco y fin:** qué es el objeto, qué cuenta como éxito y qué distinciones debe conservar la solución.
- **Forma inicial y meta-modelo:** qué tienes y qué supuestos das por hechos.
- **Forma final:** qué buscas, medido cómo.
- **Barrera:** dónde falla la doble isología y por qué la herramienta de siempre no cruza.

### Paso 2. Medir la frontera de cada forma que vas a usar

Para cada estructura, invariancia, consenso o método que piensas imponer:

- ¿Dónde se probó? ¿El terreno del problema está dentro?
- ¿Cabe el objetivo? Compruébalo en un caso pequeño antes de restringir la búsqueda a esa forma.
- El consenso cuenta como evidencia de qué isologías se han conservado, no como verdad. Busca el supuesto que todos comparten sin haberlo probado aquí.

### Paso 3. Generar candidatos

- Genera al menos 3 candidatos desde **operaciones distintas** sobre **componentes distintos** (parte 3).
- Cada candidato dice qué parte de la barrera rompe y qué paga a cambio.
- Prefiere "método de siempre más una pieza nueva" a un método inventado de cero.
- Un candidato que solo reformula la meta, o que solo refina la herramienta que ya falló, no rompe la barrera.
- **Mantén varias formas iniciales vivas.** Un solo arranque es un supuesto sin probar. Si dos formas parciales conservan isologías distintas, acóplalas.

### Paso 4. Medir

- Prueba cada candidato en el caso más pequeño que comparta la barrera del real. El que falla se descarta, y su falla es dato para el siguiente.
- Verifica el verificador: si un resultado sorprende, revisa primero la cadena de medición.

### Paso 5. El ciclo: persistir o diagnosticar

- Mientras la isología mejora (el valor sube, el error baja), **persiste** sin cambiar de operación.
- Si se estanca **dos veces seguidas**, no cambies de operación al azar: **diagnostica en qué componente está el bloqueo** con la tabla y cambia la operación de ese componente.

| Síntoma | Componente | Operaciones (parte 3) |
| --- | --- | --- |
| Mejora lenta pero sostenida | Transformador (potencia) | Sustituir la potencia (TD-02); persistir (TD-03) |
| Arranques distintos llegan a valores distintos | Forma inicial (arranque) | Sustituir el arranque, varias formas vivas (FI-05); acoplar partes (TR-04) |
| Variantes de la misma estructura dan el mismo valor | Forma inicial (estructura) | Desenfocar la estructura (FI-03) |
| Casi todo vecino de una forma válida es inválido | Frontera de lo válido | Ampliar la frontera de lo válido (TR-08) |
| Los candidatos rompen la barrera solo de palabra | Transformación | Medir en pequeño (TR-09); agregar una forma que prediga algo (TR-01, TR-02) |
| El resultado depende de cómo se mide | Medición | Distinguir medición y forma (IS-06) |
| Dos opciones explican igual todo lo medido | Medición faltante | Agregar una medición que distinga (IS-07) |
| La solución pierde algo que el fin necesitaba | Fin o foco | Declarar el fin (FN-01); desenfocar o distinguir el foco (FO-01, FO-03) |

### Paso 6. Decidir

- **Aceptar**, siempre como provisional, la forma con mejor balance: isologías conservadas menos formas agregadas.
- **Rechazar** la que necesita formas ad hoc: formas que no predicen nada nuevo.
- **Suspender** solo si ninguna medición disponible distingue las opciones. Mientras queden intentos, queda una medición posible: no te rindas, construye la medición o cambia de componente.

### Paso 7. Cerrar con la correspondencia

Al terminar, con éxito o sin él, escribe en 3 a 5 líneas la solución como MGT: qué barrera había, en qué componente estaba, qué operación la rompió, qué forma quedó encerrada por su frontera y qué falla enseñó más. Esa línea es la correspondencia que permite reconocer el mismo patrón en otro problema.

### Según el tipo de tarea

| Tarea | Fin | Pasos que pesan más |
| --- | --- | --- |
| **Resolver** (construir, optimizar, demostrar) | Alcanzar la forma final medida por el verificador | 0, 2, 4, 5 |
| **Reconciliar** dos formas que chocan | Una forma C que recupere a ambas en su terreno y prediga algo nuevo | Procedimiento de abajo |
| **Diagnosticar** un hueco o una falla | Ubicar el bloqueo en su componente | 1, 2, 5 |
| **Transferir** lo aprendido | Reconocer una correspondencia con un problema anterior | 1, 7 y la correspondencia previa como candidato del paso 3 |

### Procedimiento para reconciliar

1. **Terrenos:** para A y para B, dónde funcionan (medido), qué isologías tienen probadas y cuál es su meta-modelo.
2. **Lo compartido:** qué conservan las dos. Ahí suele estar la forma de C.
3. **El choque:** qué supuesto de una contradice a la otra. Pésalo en cada terreno. Pregunta si el choque es de fondo o es de fines distintos (FN-02), de niveles distintos (TR-03) o de mediciones distintas (IS-06).
4. **Tetralema del choque:** A vale, B vale, ambas valen en terrenos o fines distintos, o ninguna y C las sustituye. Considera las cuatro antes de elegir.
5. **Candidatos para C:** desenfocar el supuesto en choque (FI-01), agregar una forma mediadora (TR-01), cambiar de nivel para que A y B sean impresiones de un nivel más fino (TR-03), distinguir fines o terrenos (FN-02, FO-03), reconocer una correspondencia que ya estaba en ambas (IS-02).
6. **Verificar:** C recupera A en el terreno de A y B en el de B (FF-01), y predice algo medible en la zona intermedia que ninguna predecía (FF-02). Sin las dos cosas no es reconciliación: es yuxtaposición.

## Parte 3. Operaciones por componente

Cada línea: **operación** · cuándo aplica · cuándo encierra. El id remite a la Biblioteca v2, donde está la evidencia.

### Foco

- **FO-01 Desenfocar distinciones que el fin no usa** · dos configuraciones del foco dan lo mismo para el fin · encierra si junta una distinción que el fin necesita.
- **FO-02 Unificar focos** · dos focos conservan la misma forma en todos los terrenos medidos · encierra si coinciden solo en un terreno.
- **FO-03 Distinguir contenido y soporte** · al separar, una parte queda invariante frente a los cambios de la otra · encierra si separar multiplica focos sin crear ninguna invariancia.

### Forma inicial

- **FI-01 Desenfocar un supuesto del meta-modelo** · solo lo sostiene la costumbre y, al quitarlo, la isología cierra con menos formas agregadas · encierra si lo sostiene una invariancia probada en ese terreno: entonces agrega una forma (TR-01). Desenfoca completo: si siguen haciendo falta formas ad hoc, queda otro supuesto del que dependen (FI-02).
- **FI-03 Desenfocar una estructura impuesta** · varias versiones de la estructura dan el mismo valor, o en un caso pequeño el objetivo no cabe · encierra si el objetivo sí cabe: quitarla pierde la ventaja.
- **FI-04 Distinguir las partes de una propuesta** · la propuesta mezcla isologías ciertas y falsas que se pueden medir por separado · encierra si solo funciona como un todo.
- **FI-05 Sustituir el arranque; varias formas vivas** · el valor se atora desde una forma inicial, arranques distintos llegan a valores distintos, o existe un caso vecino resuelto del que partir · encierra si se varía sin medir.

### Isología y medición

- **IS-01 Detectar el hueco y nombrar la barrera** · siempre, en el paso 1 · encierra si el diagnóstico se toma por solución: ver la barrera no la rompe.
- **IS-02 Reconocer lo que ya está** · la correspondencia ya aparece en los datos o las ecuaciones y nadie la toma como real · encierra si es un parecido sin medición.
- **IS-03 Pesar un supuesto por sus invariancias en su terreno** · hay que elegir entre desenfocar (FI-01) o agregar (TR-01) · encierra si se lleva una invariancia fuera de su terreno.
- **IS-04 El consenso como impresión acumulada** · hay una opinión establecida · encierra si se toma por verdad y se deja de buscar el supuesto compartido sin probar.
- **IS-05 Decidir con el balance** · hay varias candidatas · encierra si se suspende sin plan para medir.
- **IS-06 Distinguir la medición de la forma** · una predicción falla o un resultado sorprende · encierra si toda falla se culpa a la medición.
- **IS-07 Agregar una medición que distinga** · dos opciones explican igual todo lo medido · encierra si la medición nueva confirma a las dos.
- **IS-08 Unificar impresiones independientes** · el resultado podría depender de quién lo espera · encierra si se exige independencia donde aún no puede haberla.
- **IS-09 Medir contra una línea base** · se afirma que una forma mejora una transformación · encierra si el control corre en condiciones distintas.

### Transformador

- **TD-01 Distinguir la transformación de su transformador** · las isologías prueban que el cambio ocurrió aunque no se sepa qué lo produce · encierra si se acepta el cambio sin impresiones independientes.
- **TD-02 Sustituir la potencia antes que la forma** · la forma cabe y el valor mejora con más tiempo o un motor más rápido · encierra si la forma no cabe: más potencia repite el valor.
- **TD-03 Persistir o diagnosticar** · un ciclo de intentos medibles · encierra si se persiste en una forma que no cabe.

### Transformación

- **TR-01 Agregar una forma** · el supuesto que bloquea está sostenido por invariancias y la forma nueva predice algo medible · encierra si no predice nada nuevo o reformula la meta.
- **TR-02 Agregar la pieza que rompe la barrera** · la barrera está nombrada y la herramienta estándar casi sirve · encierra si la rompe solo de palabra.
- **TR-03 Cambiar de nivel** · una regularidad de un nivel sale de muchos elementos de otro · encierra si el nivel fino no tiene isología medible.
- **TR-04 Acoplar** · una forma tiene una propiedad probada que a otra le falta · encierra si sus isologías chocan y la unión no conserva ninguna.
- **TR-05 Aprovechar la pérdida** · se sabe con precisión qué no conserva una transformación · encierra si la pérdida no está caracterizada. Candidata: un caso.
- **TR-06 Invertir la dirección** · con la dirección invertida, las isologías cuadran sin formas extra · encierra si invertir obliga a agregar formas. Candidata: un caso.
- **TR-07 Sustituir una forma** · la forma conserva casi todo pero falla siempre en el mismo punto · encierra si la nueva pierde isologías de la vieja.
- **TR-08 Ampliar la frontera de lo válido** · casi toda forma cercana viola la condición · desenfoca la distinción válido/inválido con una penalización y vuelve a enfocar al final · encierra si la búsqueda nunca vuelve a lo válido.
- **TR-09 Medir en pequeño** · existe un caso mínimo verificable · encierra si el caso pequeño no comparte la barrera del real.

### Forma final

- **FF-01 Recuperar las formas anteriores en su terreno** · la forma nueva reemplaza a formas que funcionaban · encierra si recupera una y pierde otra sin decirlo.
- **FF-02 Predecir algo nuevo y medible** · hay que aceptar una forma aún no confirmada · si la predicción aún no se puede medir, suspende; no rechaces.

### Fin

- **FN-01 Declarar el fin antes de desenfocar** · la misma transformación se juzga buena o mala según quién la use · encierra si se declara un fin donde solo actúan leyes.
- **FN-02 Distinguir fines** · dos formas parecen rivales o parecen equivalentes · encierra si se atribuye un fin a un transformador que no lo tiene.
- **FN-03 Transformar la transformación cuando cambia el fin** · el fin cambió a mitad del camino · encierra si se mide con el fin nuevo una transformación hecha para el viejo.

### Correspondencias entre operaciones

1. **La frontera:** FI-03, IS-03 e IS-04 son la misma consideración en tres componentes.
2. **Ver no es cerrar:** IS-01 ubica; TR-01 y TR-02 construyen. Ninguna sustituye a la otra.
3. **Desenfocar o agregar es una sola decisión:** IS-02, IS-03, FI-01 y TR-01, en ese orden.
4. **Distinguir crea invariancias:** FO-03, TD-01, IS-06 y FN-02.
5. **La falla es dato en toda escala:** TR-09 (un intento), TD-03 (una ronda), IS-05 (una teoría).
6. **Desenfocar temporalmente para volver a enfocar:** FI-05 (varios arranques) y TR-08 (formas inválidas) relajan una distinción para encontrar la forma y la restauran al final.

## Parte 4. Lo que el MGT no hace

- **No sustituye la técnica del dominio.** Dice qué buscar, dónde está el bloqueo y qué operación probar; la técnica la pone el resolutor.
- **No garantiza ventaja sobre un buen resolutor.** Hasta hoy, con un modelo fuerte, el MGT empata (laboratorio R2 y R3). La v0.6 apuesta a que la regla de frontera, las formas vivas y el procedimiento de reconciliación cambien eso. Es una hipótesis.
- **No se valida a sí mismo.** Solo cuenta la evidencia de pruebas con control, problemas nuevos y verificación externa (ver el Protocolo de pruebas).
- **Fuera de este texto, sin cambios:** las posiciones filosóficas, el veredicto de novedad, los ejes x y z, los niveles físico, lógico, conceptual y mental y las pruebas en datos siguen en el MGT v0.5 Consolidado. No cambian ningún paso del resolutor, por eso no entran aquí.

## Adenda. Verificar una reconciliación sin ajustarla a los dos lados

- **Predicción cruzada.** Una forma C cuenta como reconciliación solo si, fijada con los datos de un terreno, predice el otro terreno sin parámetros nuevos. Si C solo cuadra cuando la ajustas a los dos a la vez, es yuxtaposición con costura: los parámetros de la costura absorben cualquier desacuerdo, también un error de medición.
- **Grados de libertad.** C debe necesitar menos parámetros libres que A y B por separado. Una forma de cruce genérica entre dos leyes agrega libertad sin agregar mecanismo. Busca primero un transformador que genere los dos regímenes.
- **El residuo de la predicción cruzada es información.** Si C fijada con un terreno predice el otro con un desfase sistemático y estable (un factor, un corrimiento, una deriva), ese desfase es un hallazgo sobre la medición de ese terreno (IS-06), no algo que C deba absorber. Pregunta qué terreno observa el sistema de forma directa y cuál pasa por un transformador más (un instrumento, una escala, un modelo intermedio).
