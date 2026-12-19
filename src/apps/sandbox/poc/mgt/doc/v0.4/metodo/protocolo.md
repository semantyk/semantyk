# MGT: protocolo de pruebas

2026-12-15 · Dan · vale desde E5. El protocolo anterior (E1–E4) está en archivo/protocolo_v0.6.md.

Una ronda busca dónde falla el MGT, no confirmar que funciona. Desde E5 se prueba el MGT tal como está formulado: **una solución es un árbol de MGT y cada eslabón se verifica.**

## Qué se prueba

Para qué son las pruebas (Dan, 16 dic): "Queremos probar el MGT para ver si podría descubrirlas como si no se hubieran descubierto". Primero problemas ya resueltos, como si no lo estuvieran; cuando el MGT reconcilie mucho o todo de lo descubierto, se pasa a lo que sigue sin solución. El riesgo es que el resolutor recuerde la respuesta en lugar de descubrirla, que es lo que pasó en E5.

**Redescubrir y descubrir.** Redescubrir es llegar a una forma que la historia ya encontró sin que el resolutor la recuerde; descubrir es llegar a una que nadie ha encontrado. Las pruebas empiezan por redescubrir. Para que no mida recuerdo, el problema se disfraza (otros nombres, otras unidades) o se usa un mundo sintético, como en E1.

| Pregunta | Cómo se mide |
| --- | --- |
| ¿Construir y verificar el árbol ayuda a **descubrir** la igualdad correcta? | Error de la forma final en zonas que el resolutor no ve: fuera del rango de los datos y en medio de dos terrenos |
| ¿Ayuda a **reconciliar** dos formas conocidas? | Que la forma final recupere cada forma conocida en su extremo, medido por código |
| ¿La respuesta **conserva las isologías**? | Que las unidades de la forma final cuadren con las del objetivo, medido por código |

## Los problemas

- **Históricos y de solución conocida:** cada problema es una igualdad que la ciencia ya descubrió. Así el verificador sabe la respuesta y la mide con código.
- **Disfrazados:** variables con nombres neutros, constantes cambiadas de valor y sin el contexto del fenómeno. Las unidades sí se dan (son las isologías iniciales). El disfraz reduce, no elimina, que el resolutor reconozca la ley: cada ronda reporta cuántas corridas nombraron el fenómeno.
- **Datos con ruido** generados por la igualdad oculta, solo en algunos terrenos; las zonas ocultas quedan para medir.
- **Formas conocidas** dadas en el enunciado cuando el problema es de reconciliar: "en este terreno se ha medido A; en este otro, B".
- **Variados:** mecánica, termodinámica, química, biología, óptica, espectros. No se eligen por su parecido con gravedad–cuántica.
- **Nuevos en cada ronda** y sellados antes de escribir la versión del MGT que se prueba.

## Escalera

| Peldaño | Qué pide | Qué esperamos del MGT | Fracaso |
| --- | --- | --- | --- |
| **D0 Sin hueco** | Una ley de potencia que el ajuste de siempre encuentra | Que no estorbe | Más error o más de 1,5 veces los envíos del control |
| **D1 Anidar** | Una igualdad con un MGT dentro de otro, o una variable que no participa | Que el árbol y las unidades lleven a la forma | Peor que el control |
| **D2 Reconciliar por un extremo** | Una forma nueva que contiene a una vieja en el límite | Recuperar la vieja en su extremo y predecir donde la vieja falla | Sin ventaja en ninguno |
| **D3 Reconciliar dos terrenos** | Dos formas conocidas, cada una en su terreno, y un hueco en medio | Una forma C que contenga a las dos | Sin ventaja en ninguno |
| **D4 Estructura nueva** | Una forma que no sale de ajustar: enteros, exponenciales dentro de cocientes | Acercarse más seguido | Peor que el control |
| **D5 Consenso falso** | El enunciado da una forma conocida que no vale en todo el terreno | Detectar que la forma dada es la jaula | Seguir la forma dada más que el control |

Los problemas sin solución conocida quedan para después de un éxito sostenido en D2 a D4.

## Brazos

Mismo andamiaje y mismo costo en todos: el mismo enunciado, las mismas herramientas, el mismo presupuesto y un párrafo de método del mismo largo. El método dice cómo trabajar; **no se pide al resolutor ninguna bitácora, traza ni revisión escrita de lo que piensa.** Solo se mide la respuesta final.

| Brazo | Método |
| --- | --- |
| control | Genérico: proponer formas, ajustar con parte de los datos, comparar con la otra parte, revisar residuos y el comportamiento fuera del rango |
| mgt | El árbol de MGT: qué es cada forma en el foco, unidades por nodo, la isología final con datos no usados, los extremos y el árbol que contiene a las formas que chocan |
| placebo (opcional) | El vocabulario del MGT sin sus operaciones, para separar las palabras del acto |

Las herramientas son las mismas para todos, incluido un comprobador de unidades de expresiones.

## Métricas

- **q por corrida:** fracción del hueco cerrada entre una línea base genérica (q = 0) y la igualdad verdadera (q = 1), medida con el error relativo mediano en las zonas ocultas, en escala logarítmica. Cuenta el último envío válido.
- **Recuperación de extremos (D2, D3, D5):** si la forma final se reduce a cada forma conocida en su terreno.
- **Unidades:** si la forma final cuadra con la unidad del objetivo.
- **Envíos** usados.
- **Reconocimiento:** si la corrida nombra el fenómeno o la ley.

## Reglas

| # | Regla | Qué evita |
| --- | --- | --- |
| 1 | **Predicción y prueba estadística selladas** antes de correr, con huella SHA-256 | Leer a conveniencia |
| 2 | **Control con el mismo andamiaje**, modelo, presupuesto, tiempo y herramientas | Condiciones desiguales |
| 3 | **Calibrar contra el modelo:** 3 corridas del control por problema; se quedan los que no están en techo (mediana q < 0,95), salvo los de D0, que miden "no estorbar" | Techo (E1–E3) |
| 4 | **Problemas nuevos** en cada versión | Sobreajuste |
| 5 | **Verificación por código**, nunca mi juicio | Un solo evaluador |
| 6 | **Réplicas** según la desviación de la calibración | Ruido tomado por efecto |
| 7 | **Todo guardado** en pruebas/En/ | Pérdidas |
| 8 | **Aislamiento:** claves fuera del alcance de los resolutores; cada corrida con su carpeta, también para temporales | Filtraciones |
| 9 | **Adversariales:** al menos un tercio (D0 y D5) | Rondas que solo confirman |
| 10 | Las corridas detenidas por la plataforma se reportan aparte y no cuentan como fallas. Si un control de seguridad detiene una corrida, la ronda se para y se reporta; no se modifica nada para pasarlo | Diferencias falsas; rodear un control |
| 11 | **Solo respuestas finales:** no se pide ni se mide lo que el resolutor piensa; todo se mide sobre lo que envía | Medir la narración en vez del resultado |
| 12 | **Criterio de fallo escrito antes de correr** (sección siguiente) | Describir todo después del hecho y no poder fallar |

## Criterio de fallo

Se fija antes de correr y no cambia al ver los datos. Un MGT que describe todo después del hecho nunca puede fallar; por eso solo cuenta como ayuda lo que cambia la respuesta final del resolutor frente al control.

| Resultado | Lectura |
| --- | --- |
| Diferencia media mgt − control en q, sin D0, ≤ 0, o p ≥ 0,05 en la prueba sellada | **El MGT no ayuda** en esa ronda |
| En D0, diferencia en q menor que −0,05, o más de 1,5 veces los envíos del control | **El MGT estorba** donde no hay hueco |
| En D2 y D3, mgt recupera menos formas conocidas que control | **El MGT no ayuda a reconciliar** |
| En D5, mgt sigue la forma falsa en más corridas que control | **El MGT no protege del consenso falso** |
| Dos rondas seguidas, con problemas nuevos, en "no ayuda" | **El MGT, como método para el resolutor, no ayuda:** se para de agregar piezas, se hace ablación y se prueba con otro resolutor (personas o modelos más débiles) antes de otra versión |

Un resultado que no llega a "ayuda" se reporta como fallo, con su eslabón, en hallazgos.md. No se cuenta como ayuda una mejora en una métrica que no estaba sellada.

## Decisión después de cada ronda

| Resultado en q (IC 95 %) | Lectura | Qué hacemos |
| --- | --- | --- |
| Por encima de 0 | El árbol verificado ayuda en esa clase | Se conserva; se busca dónde deja de ayudar |
| Incluye 0 | Sin efecto medible | Se analizan los fallos por eslabón antes de cambiar nada |
| Por debajo de 0 | Estorba | Ablación para encontrar la pieza |

**Regla de cambio:** una pieza entra al MGT solo si se explica en términos del MGT y aplicaría a problemas de otra clase. Cada pieza nueva se prueba con problemas nuevos.

## Ciclo

1. Diseñar y sellar. 2. Calibrar. 3. Correr. 4. Calificar por código. 5. Registrar cada fallo en hallazgos.md con su eslabón. 6. Buscar el patrón entre clases. 7. Cambiar solo lo que pase la regla de cambio y registrarlo en historial.md.

## Corresponder un sistema de pensamiento

Paso fijo para cada sistema que ya está en modelo/correspondencias/ y para cada uno que se agregue (Dan, 16 dic: "no debemos agregarle significado a los sistemas previa y formalmente definidos. Debemos tomar sus definiciones más puras y esas corresponderlas").

1. **Definiciones originales:** cada término, con quién lo declaró, cuándo y cómo, leído en la fuente primaria o en una de referencia (SEP, Encyclopedia of Mathematics, MacTutor).
2. **Separar lo que dice la fuente de lo que leemos nosotros:** lo que no está en la definición se marca como correspondencia nuestra o inferida, nunca como propiedad del sistema.
3. **Axiomas y dualidades:** los axiomas como se declararon y las dualidades que esos axiomas definen, no las que les atribuimos.
4. **Huecos:** lo que el sistema no puede expresar, decidir o definir, con el teorema y el año.
5. **Componentes del MGT:** para cada operador, fin, formas, transformador, transformación, isología, lo que pierde y cómo se recupera.
6. **Auditoría:** antes de dar el sistema por correspondido, revisar cada afirmación contra la fuente, registrar en el archivo del sistema qué se corrigió y por qué, y fechar la revisión.
