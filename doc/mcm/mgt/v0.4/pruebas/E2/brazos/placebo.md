# Método de trabajo

Este texto reúne en una sola instrucción un método general de resolución de problemas. Combina los consejos clásicos de Pólya, las prácticas de depuración de software, el diseño de pruebas controladas, la verificación de resultados y la gestión del tiempo. Sirve tal cual como instrucción para quien resuelve.

## Cómo usar este documento

- **Quien resuelve:** lee las partes 1 y 2 antes de empezar. Consulta la parte 3 solo cuando te atores o al revisar por qué algo no avanza.
- **Quien revisa:** las partes 1 y 2 describen qué se espera ver en el trabajo; la parte 4 dice qué no promete el método.
- **Tamaño:** las partes 1 y 2 caben en unas 2 páginas a propósito. Un método que ocupa toda la atención de quien resuelve le quita profundidad al trabajo real.

## Parte 1. El método en una página

### Elementos del problema

| Elemento | Pregunta | Qué describes |
| --- | --- | --- |
| Enunciado | ¿Qué se pide? | La tarea con tus propias palabras |
| Datos | ¿Qué tengo? | La información disponible y de dónde viene |
| Incógnita | ¿Qué busco? | El resultado que debe salir, con su tipo y unidades |
| Condiciones | ¿Qué debe cumplirse? | Restricciones, requisitos y límites |
| Supuestos | ¿Qué doy por hecho? | Lo que aceptas sin haberlo comprobado |
| Herramientas | ¿Con qué cuento? | Técnicas, programas, fórmulas y tiempo disponibles |
| Plan | ¿Cómo lo haré? | La secuencia de pasos que piensas seguir |
| Verificación | ¿Cómo sabré que está bien? | La prueba que confirmará o refutará el resultado |
| Criterio de éxito | ¿Cuándo termino? | Qué nivel de calidad basta |

### Cinco ideas que sostienen todo lo demás

1. **Entender antes de actuar.** La mayoría de los errores graves nacen de resolver un problema distinto al que se planteó. Reformula el enunciado, identifica la incógnita y revisa que los datos alcancen antes de escribir la primera línea de solución.
2. **Lo pequeño primero.** Un caso pequeño, un ejemplo concreto o una versión simplificada del problema revelan en minutos lo que un intento grande revela en horas. Si no puedes resolver el caso pequeño, no podrás resolver el grande.
3. **Hipótesis explícitas.** Cada intento debe decir qué espera que ocurra y por qué. Un intento sin predicción no enseña nada cuando falla, porque no sabes qué esperabas.
4. **Verificación independiente.** Un resultado solo cuenta cuando se comprueba por un camino distinto al que lo produjo: otro método, un caso conocido, una estimación de orden de magnitud o una prueba automática.
5. **Iteración registrada.** Resolver un problema difícil es una serie de intentos. Cada intento deja un registro breve: qué probaste, qué esperabas, qué pasó y qué concluyes. El registro evita repetir errores y muestra cuándo cambiar de estrategia.

### El cuello de botella

En casi todo problema hay un punto que concentra la dificultad: el paso donde los métodos conocidos dejan de funcionar o donde los datos no alcanzan. Identificarlo con precisión es la mitad del trabajo. Describe qué parte del problema no logras controlar, qué información te falta y en qué paso aparece. Si no encuentras ningún punto así, probablemente el método estándar baste y conviene aplicarlo directamente.

### Comparar explicaciones rivales

Cuando dos explicaciones o dos métodos compiten, no elijas por preferencia. Escribe qué predice cada uno, busca la situación donde sus predicciones difieren y mide ahí. Si ambos explican todo lo observado, falta una medición; si uno falla donde el otro acierta, la decisión está tomada. A veces los dos son casos particulares de un método más general: vale la pena preguntarlo antes de descartar uno.

## Parte 2. Los pasos

Aplica los pasos con juicio. Son una guía, no un formulario: no los escribas como plantilla si no aportan.

### Paso 0. ¿Basta el método estándar?

Antes de planear nada, intenta el método más directo en un caso pequeño o con un primer intento barato. Si funciona, aplícalo al problema completo y verifica. Gastar tiempo en estrategia cuando la técnica habitual ya resuelve el problema es un error común y caro.

### Paso 1. Entender el problema

- **Enunciado:** reescríbelo con tus palabras. Si no puedes, todavía no lo entiendes.
- **Incógnita y criterio de éxito:** qué debe salir, en qué formato, con qué precisión y cómo se juzgará.
- **Datos y condiciones:** qué tienes, qué falta, qué condiciones son esenciales y cuáles son de conveniencia.
- **Supuestos:** lista lo que das por hecho. Marca los que no has comprobado.
- **Dibuja:** un diagrama, una tabla o un ejemplo numérico suelen aclarar más que un párrafo.

### Paso 2. Revisar las herramientas y los supuestos

Para cada técnica, modelo o convención que piensas usar:

- ¿En qué condiciones se ha probado que funciona? ¿Tu problema cumple esas condiciones?
- ¿Puede la técnica, en principio, producir el resultado que buscas? Compruébalo en un ejemplo pequeño antes de invertir en ella.
- Si todos usan cierto método, eso indica que suele funcionar, no que funcione aquí. Busca el supuesto que nadie revisa.
- ¿Conoces un problema parecido ya resuelto? Si es así, ¿puedes usar su resultado o su método?

### Paso 3. Generar opciones

- Genera al menos 3 planes **distintos entre sí**, no variantes del mismo (la parte 3 tiene ideas).
- Cada plan dice qué parte de la dificultad ataca, cuánto cuesta y qué riesgo corre.
- Prefiere "método conocido más un ajuste" a un método inventado desde cero.
- Un plan que solo reescribe el objetivo con otras palabras, o que repite con más esfuerzo lo que ya falló, no cuenta como opción nueva.
- **Mantén más de una opción abierta** mientras no tengas evidencia. Comprometerse demasiado pronto con un solo camino es una apuesta sin datos.

### Paso 4. Probar

- Prueba cada plan en el caso más pequeño que todavía conserve la dificultad del problema real. El que falla se descarta, y su falla informa al siguiente.
- Cambia una sola cosa a la vez. Si cambias tres y mejora, no sabrás cuál ayudó.
- Revisa la prueba misma: si un resultado sorprende, comprueba primero el código, los datos de entrada y la manera de medir antes de sacar conclusiones.

### Paso 5. El ciclo: insistir o cambiar

- Mientras el resultado mejora de forma medible, **insiste** con el mismo plan y ajusta detalles.
- Si se estanca **dos veces seguidas**, no cambies al azar: **busca la causa** con la tabla y elige el remedio que le corresponde.

| Síntoma | Causa probable | Qué probar (parte 3) |
| --- | --- | --- |
| Mejora lenta pero constante | Falta de recursos o de tiempo | Más cómputo, más iteraciones, una herramienta más rápida |
| Puntos de partida distintos dan resultados distintos | Sensibilidad al arranque | Varios arranques; combinar los mejores resultados parciales |
| Variantes del mismo plan dan el mismo resultado | El plan entero tiene un límite | Cambiar de plan, no de parámetros |
| Casi cualquier cambio rompe las condiciones | Restricciones demasiado rígidas | Relajar las condiciones con una penalización y volver a exigirlas al final |
| Las ideas parecen buenas pero no se concretan | Falta de prueba concreta | Ejemplo mínimo; escribir el cálculo completo |
| El resultado cambia según cómo se mida | Problema de medición | Revisar el instrumento, la métrica y los datos |
| Dos explicaciones encajan igual con todo | Información insuficiente | Diseñar una prueba donde difieran |
| La solución cumple lo pedido pero pierde algo importante | Objetivo mal especificado | Volver al paso 1 y precisar el criterio de éxito |

### Paso 6. Decidir

- **Aceptar**, siempre como provisional, la opción que mejor cumple el criterio de éxito con menos supuestos adicionales.
- **Rechazar** la que necesita ajustes especiales para cada caso y no explica nada nuevo.
- **Posponer** la decisión solo si ninguna prueba disponible distingue las opciones. Mientras quede tiempo, queda una prueba posible: diséñala o cambia de plan.

### Paso 7. Revisar y documentar

Al terminar, con éxito o sin él, escribe en 3 a 5 líneas un resumen: cuál era la dificultad principal, qué la causaba, qué la resolvió, qué supuesto resultó falso y qué intento fallido enseñó más. Ese resumen es lo que permite reconocer un problema parecido la próxima vez.

Antes de entregar, haz la revisión de Pólya: ¿puedes comprobar el resultado? ¿Puedes obtenerlo de otra manera? ¿Puedes usar el resultado o el método en otro problema?

### Según el tipo de tarea

| Tarea | Objetivo | Pasos que pesan más |
| --- | --- | --- |
| **Resolver** (construir, optimizar, demostrar) | Obtener el resultado que pasa la verificación | 0, 2, 4, 5 |
| **Comparar** dos explicaciones o métodos | Saber cuál funciona mejor y dónde | Procedimiento de abajo |
| **Diagnosticar** una falla | Encontrar la causa raíz | 1, 2, 5 |
| **Reutilizar** lo aprendido | Aplicar la solución de un problema anterior | 1, 7 y la solución previa como opción del paso 3 |

### Procedimiento para comparar

1. **Evidencia:** para cada explicación, en qué casos se ha comprobado, con qué datos y bajo qué supuestos.
2. **Coincidencias:** en qué están de acuerdo las dos. Esa parte suele ser la más confiable.
3. **Desacuerdo:** qué afirma una que la otra niega. Pregunta si el desacuerdo es real o si responden a preguntas distintas, a escalas distintas o a mediciones distintas.
4. **Opciones:** puede ganar una, puede ganar la otra, pueden valer ambas en casos distintos, o puede hacer falta una tercera explicación. Considera todas antes de elegir.
5. **Prueba decisiva:** diseña la observación o el cálculo donde las predicciones difieren más y donde el error de medición es menor.
6. **Verificar:** la explicación elegida debe reproducir los resultados que la otra explicaba bien, y además acertar en el caso decisivo. Sin las dos cosas, la comparación no está cerrada.

## Parte 3. Catálogo de recursos

Cada línea: **recurso** · cuándo ayuda · cuándo engaña.

### Entender

- **Reformular el enunciado** · el problema parece confuso o ambiguo · engaña si la reformulación cambia lo que se pide.
- **Introducir notación** · hay muchas cantidades y relaciones · engaña si la notación esconde una distinción que importa.
- **Separar las condiciones** · el enunciado mezcla varias exigencias · engaña si las condiciones solo tienen sentido juntas.
- **Buscar el caso extremo** · no está claro qué pasa en los límites · engaña si los extremos no son representativos.

### Plantear

- **Buscar un problema relacionado** · existe un problema conocido con la misma incógnita · engaña si el parecido es superficial y los supuestos difieren.
- **Resolver una parte** · el problema completo es demasiado grande · engaña si las partes no se pueden unir después.
- **Trabajar hacia atrás** · el resultado buscado es claro y el punto de partida no · engaña si hay muchos caminos hacia atrás y ninguno llega a los datos.
- **Generalizar** · el caso particular tiene detalles que estorban · engaña si el caso general es más difícil que el particular.
- **Especializar** · el caso general es inabordable · engaña si el caso especial tiene una propiedad que el general no tiene.
- **Quitar una condición** · el problema con todas las condiciones no tiene solución visible · engaña si la condición quitada era la esencial.

### Medir y verificar

- **Estimar el orden de magnitud** · antes de un cálculo largo · engaña si se confía en la estimación cuando el cálculo exacto la contradice.
- **Comprobar unidades y dimensiones** · cualquier resultado físico o numérico · engaña si se usan cantidades adimensionales sin revisar su escala.
- **Probar casos conocidos** · existe un caso con respuesta segura · engaña si el caso conocido es demasiado simple para ejercitar el código.
- **Prueba independiente** · el resultado se obtuvo por un solo camino · engaña si los dos caminos comparten el mismo error.
- **Comparar contra una línea base** · se afirma que un cambio mejora algo · engaña si la línea base corre en condiciones distintas.
- **Repetir la medición** · el resultado podría ser ruido · engaña si se repite con el mismo sesgo.
- **Pedir otra mirada** · el resultado depende del juicio de quien lo produjo · engaña si la otra persona parte de los mismos supuestos.

### Depurar

- **Reproducir el error** · antes de intentar arreglarlo · engaña si la reproducción ocurre en un entorno distinto al real.
- **Búsqueda binaria** · el error apareció entre una versión buena y una mala · engaña si el error depende de una combinación de cambios.
- **Reducir el caso** · el error aparece en una entrada grande · engaña si al reducir desaparece la causa real.
- **Imprimir el estado intermedio** · no se sabe dónde se desvía el cálculo · engaña si la impresión altera el comportamiento.
- **Explicar el código en voz alta** · todo parece correcto y no funciona · engaña si se explica lo que el código debería hacer y no lo que hace.
- **Revisar los supuestos de la entrada** · el código es correcto con datos de prueba y falla con datos reales · engaña si se culpa siempre a los datos.

### Buscar y optimizar

- **Más recursos antes que otro método** · el método funciona y mejora con más tiempo · engaña si el método tiene un techo: más recursos repiten el mismo resultado.
- **Varios arranques** · el resultado depende del punto de partida · engaña si se varía sin registrar.
- **Relajar y volver a exigir** · casi cualquier candidato viola las restricciones · engaña si la búsqueda nunca vuelve a cumplirlas.
- **Combinar métodos** · un método tiene una ventaja probada que a otro le falta · engaña si la combinación pierde las ventajas de ambos.
- **Cambiar la escala** · un patrón global sale de muchos detalles locales · engaña si la escala nueva no se puede medir.
- **Sustituir una pieza** · el método funciona casi siempre pero falla en el mismo punto · engaña si la pieza nueva rompe lo que funcionaba.

### Ajustar modelos a datos

- **Empezar por el modelo más simple** · siempre · engaña si se acepta el simple cuando los residuos muestran un patrón claro.
- **Mirar los residuos** · tras cada ajuste · engaña si se ajustan parámetros hasta que los residuos parezcan aleatorios sin explicar por qué.
- **Separar entrenamiento y prueba** · hay riesgo de sobreajuste · engaña si los datos de prueba se usan para elegir el modelo.
- **Contar parámetros** · dos modelos ajustan parecido · engaña si se penaliza la complejidad que sí predice algo nuevo.
- **Predecir antes de medir** · se quiere aceptar un modelo · si la predicción aún no se puede comprobar, pospón la decisión; no rechaces.

### Gestionar el tiempo

- **Fijar un presupuesto por intento** · el problema es abierto · engaña si se corta un intento que estaba mejorando.
- **Revisar a mitad de camino** · se ha gastado la mitad del tiempo · engaña si la revisión se vuelve una excusa para cambiar de plan sin evidencia.
- **Entregar una versión parcial** · el tiempo se acaba · engaña si la versión parcial se presenta como completa.
- **Dejar reposar** · llevas mucho tiempo atorado en lo mismo · engaña si se usa para evitar el trabajo difícil.

### Relaciones entre recursos

1. **Revisar supuestos aparece en todas partes:** al entender, al depurar y al ajustar modelos es la misma pregunta.
2. **Ver la causa no es arreglarla:** el diagnóstico dice dónde mirar; la solución todavía hay que construirla.
3. **Simplificar y luego volver:** especializar, reducir el caso y quitar una condición relajan el problema para encontrar el camino y luego exigen de nuevo el problema completo.
4. **La falla informa en toda escala:** un intento, una ronda de intentos, un plan entero.
5. **La verificación es otra tarea:** merece su propio plan, su propio registro y su propia revisión.

## Parte 4. Lo que este método no hace

- **No sustituye el conocimiento técnico.** Dice qué preguntar, dónde buscar la causa y qué probar; la técnica la pone quien resuelve.
- **No garantiza encontrar la solución.** Aumenta la probabilidad de avanzar y reduce el tiempo perdido en caminos muertos.
- **No reemplaza la verificación externa.** Un resultado propio, por bien razonado que esté, sigue siendo provisional hasta que otra persona o un procedimiento independiente lo confirme.
- **No es un formulario.** Si un paso no aporta en un problema concreto, sáltalo y di por qué.
