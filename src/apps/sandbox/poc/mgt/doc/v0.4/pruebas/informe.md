# Pruebas del MGT: informe de la noche (E1, E2, E3)

2026-12-15, 06:00–14:40 UTC. El detalle de cada ronda está en E1/informe.md, E2/informe.md y E3/informe.md; todos los fallos, en hallazgos.md.

## En breve

1. En las tres rondas, con problemas nuevos, sellado y calificación por código, el MGT **empata** con el resolutor solo en q.
2. Pero E3 encontró algo que E1 y E2 no: **puesto dentro del ciclo de trabajo, el MGT cambia lo que hace el resolutor** (9 de 9 corridas hacen el acto, contra 0 de 9 del control), y da una ganancia pequeña, +0,019, que no alcanza a ser evidencia.
3. El obstáculo principal ya no parece ser el MGT, sino **cómo lo medimos**: la mayoría de los problemas quedan en techo con el modelo solo.

## Qué es hecho y qué es borrador

| Pieza | Estado |
| --- | --- |
| modelo/MGT.md (v0.6) y el Doc "MGT v0.6" | Hecho, sin tocar esta noche |
| modelo/versiones/v0.7-borrador.md | **Borrador sin aprobar.** Probado en E2: sin efecto medible |
| Revisión en el ciclo (E3/brazos/revisor_mgt.md) | **Borrador de prueba**, no es parte del MGT. Es la primera pieza que cambió el acto |
| metodo/protocolo.md | Hecho (v0.6); las lecciones de E2 y E3 aún no están incorporadas |
| E1, E2, E3 | Hechas: diseño, sello, corridas, calificación, informe |
| hallazgos.md | Al día: F27, P29–P33 y D05 nuevos |
| E4 (réplica de E3) | Problemas y diseño sellados; **falta calibrar y correr** |

## Las tres rondas

| Ronda | Dónde actúa el MGT | Problemas medidos | Brazos | Diferencia MGT − control en q | Acto del MGT |
| --- | --- | --- | --- | --- | --- |
| E1 | Texto leído al empezar (v0.6) | 22 casos; 16 de 18 en techo | control, placebo, MGT | −0,001 [−0,003; 0,000] | 0 de 22 dejaron rastro del método |
| E2 | Texto al empezar (v0.6 y v0.7) más traza | 10 de 25; 13 de 23 en techo | control, placebo, v0.6, v0.7 | +0,003 [−0,015; +0,025] | Igual en todos los brazos; vocabulario sin acto (F26) |
| E3 | Revisión obligatoria antes de cada envío | 3 de 15; 12 de 15 en techo | control, placebo, MGT, con el mismo andamiaje | +0,019 (3 problemas, p = 0,045 no sellado) | 9 de 9 (placebo 1, control 0) |

En las tres, el placebo (vocabulario del MGT sin sus operaciones) no se separa del control.

## ¿Dónde está el problema: en el MGT, en cómo lo medimos o en el resolutor?

Las tres hipótesis no se excluyen. Esto es lo que dice la evidencia de hoy y lo que haría falta para separarlas.

**1. La medición.** El techo aparece en las tres rondas (E1 16/18, E2 13/23, E3 12/15). Si el resolutor solo ya llega a 0,95 o más, ningún método puede mostrar ganancia. Además, la referencia del generador (testigo) fija el máximo, y en E2 el modelo superó al testigo en los cinco problemas de construcción.
- A favor: el techo es constante y se repite con tres criterios de selección distintos.
- Lo que la separaría: 10 a 12 problemas donde el resolutor solo quede claramente bajo el techo (q 0,4 a 0,85) de forma estable en 3 calibraciones. Si ahí el MGT sigue empatando, la medición no es la explicación.

**2. El resolutor.** Un modelo fuerte ya reconcilia por su cuenta: en E2, la operación la decidió el problema, no el brazo (F25); en E3, los tres brazos reconocieron el efecto de Jensen en G05.
- A favor: el MGT describe en buena parte lo que el modelo ya hace.
- Lo que la separaría: la misma prueba con resolutores más débiles (un modelo pequeño) o con personas. Si el MGT ayuda a un resolutor débil y no a uno fuerte, el empate es del resolutor, no del MGT.

**3. El MGT.** Como texto previo no hace nada (E1, E2). Como revisión en el ciclo cambia el acto y da una ganancia pequeña donde el acto importa (G07: las curvas paramétricas que forzó el conteo de parámetros dieron 0,931 contra 0,91–0,92). En G05 el acto ocurrió y no bastó (F27).
- A favor de "el MGT sirve, pero solo actuando": E3.
- Lo que la separaría: replicar E3 con más problemas bajo el techo, con la prueba estadística sellada, y una ablación: el revisor mgt sin la sección 4 (forma común y conteo), y la sección 4 sola. Si la ganancia desaparece sin la sección 4, el efecto está en esa operación del MGT.

Mi lectura: hoy pesa más la medición, después el resolutor. El MGT dejó de ser inerte en E3, pero todavía no sabemos si eso vale algo fuera de tres problemas.

## Qué aprendimos del método de prueba

1. **El lugar del MGT importa más que su redacción.** Cambiar el texto (v0.6 → v0.7) no cambió nada; cambiar dónde actúa cambió el acto.
2. **Hay que medir el acto, no solo el resultado.** La adherencia por código (una ecuación y un conteo de parámetros en la sección 4) separó los brazos sin clasificador y sin ambigüedad.
3. **Calibrar contra el modelo es obligatorio,** y 3 corridas por problema bastan: la variación entre corridas en E3 fue pequeña (rango ≤ 0,05).
4. **Un control con el mismo andamiaje es necesario.** Sin el revisor genérico de igual costo no podríamos atribuir nada al MGT.
5. **El vocabulario delata el brazo** (E2, P27) y no basta para cumplir (F26).
6. **El aislamiento por carpeta no alcanza:** los resolutores escriben en /tmp compartido (P30). Ninguno leyó claves en ninguna ronda.
7. **Los controles de seguridad de la plataforma detienen algunas corridas** (E2: 4 de 65; E3: 3 de 72) y hay que reportarlas aparte (P26, P32).
8. **Sellar también la prueba estadística,** no solo las predicciones (P31).

## Lo que quedó listo para la opción 1 (E4)

- **Hecho:** 16 problemas nuevos (H01–H16) con una referencia más exigente, `casi` (la forma correcta con un mecanismo omitido), y sin las familias que quedaron en techo en E3. Diseño y predicciones selladas antes de cualquier dato (E4/diseno.md), con la prueba estadística sellada y un cuarto brazo, mgt_sin4, que quita la sección 4 del revisor.
- **No hecho:** la calibración. El límite de uso de 5 horas de la cuenta cortó las corridas a las 12:48 UTC antes del primer envío. El límite se reinició a las 14:30 UTC.
- **Para arrancar:** 48 corridas de calibración y, si al menos 8 problemas quedan bajo el techo, de 96 a 144 corridas principales. Instrucciones en E4/estado.md.

## Resolutores más débiles (opción 2)

Aquí no hay ninguno de verdad. Los subagentes solo pueden correr en modelos iguales o más grandes que el mío (no hay Sonnet ni Haiku en esta sesión), no hay clave de API ni modelos locales. Dos opciones que sí existen:
- Un resolutor sin ejecución de código (solo leer y escribir), mucho más débil para estos problemas.
- Correr los subagentes con menos esfuerzo de razonamiento, pero eso solo lo puedo hacer si tú me lo pides.
Con personas haría falta otro diseño.

## Avisos

- Las 3 corridas de E3 detenidas por controles de seguridad de la plataforma no se reintentaron: r958b1273, r2a79c68d y r2612c0de.
- E3 arrancó con una nota de la conversación principal, no con tu respuesta a la pregunta "¿Preparo E3?", que sigue sin contestar.
- El informe de E2 no reportó todas las carpetas escritas fuera de lugar; lo corregí en hallazgos.md (D05).

## Preguntas para Dan

1. ¿Incorporamos la revisión en el ciclo al MGT, como un paso del procedimiento (por ejemplo, "antes de dar por buena una forma, escribe la forma común, sus transformaciones y cuenta sus parámetros"), o la dejamos como herramienta de prueba hasta replicarla?
2. ¿Apruebo, descarto o fusiono el borrador v0.7 con lo que mostró E3? E2 no le encontró efecto.
3. ¿Corro E4? Es mi recomendación: está sellada y lista; solo falta calibrar (48 corridas) y, si al menos 8 problemas quedan bajo el techo, la ronda principal (96 a 144 corridas). Usa bastante del límite de la cuenta.
4. Para salir del techo, ¿prefieres problemas más difíciles con el mismo resolutor, o probar con un resolutor más débil o con personas? Sé que prefieres mejorar el MGT antes que probar con modelos pequeños. Lo segundo es lo único que separa la hipótesis del resolutor, y el plan contra el sobreajuste lo preveía si el MGT no superaba al resolutor tras 1–2 versiones.
5. ¿Te sirve el informe así, o quieres otra forma de leer los resultados (por ejemplo, un Doc con las tres rondas)?
