# E2: diseño

Ronda E2 del programa de pruebas del MGT. Se sella antes de la primera corrida principal; el sello (huellas SHA-256 con hora real de archivo) está en sellos/.

## Qué se pregunta

1. ¿El borrador v0.7 mejora a la v0.6 en problemas donde el modelo solo no llega al techo?
2. ¿Alguna versión del MGT supera al control y al placebo?
3. ¿Los resolutores aplican de verdad el método? (traza de adherencia)

## Problemas

Se generaron 25 candidatos sintéticos nuevos (problemas/E01–E25, clave fuera del proyecto en /home/user/.e2k), en cuatro familias: reconciliación (E01–E10), estructura (E11–E15), construcción (E16–E20) e inverso (E21–E25). Cada uno pasó tres referencias del generador: testigo ≥ 0,9, identificable ≥ 0,6, ingenua entre 0,1 y 0,45.

**Calibración:** una corrida del brazo control por candidato, con las mismas instrucciones de la ronda (fase "calibracion", registros/ con fase en asignacion.jsonl). Resultado (q):

| Problema | q | Problema | q | Problema | q |
| --- | --- | --- | --- | --- | --- |
| E01 | 0,895 | E10 | sin dato | E19 | 1,000 |
| E02 | 0,948 | E11 | 1,000 | E20 | 1,000 |
| E03 | 0,938 | E12 | 0,899 | E21 | 0,323 |
| E04 | 0,953 | E13 | sin dato | E22 | 0,999 |
| E05 | 0,999 | E14 | 0,842 | E23 | 0,993 |
| E06 | 0,933 | E15 | 0,615 | E24 | 0,994 |
| E07 | 0,996 | E16 | 1,000 | E25 | 0,963 |
| E08 | 0,918 | E17 | 1,000 | | |
| E09 | 0,872 | E18 | 1,000 | | |

- E10 y E13: la corrida de calibración se detuvo por un control de seguridad de la plataforma antes de enviar. Quedan fuera; no se reintentaron.
- Ningún resolutor dijo reconocer su problema ni la respuesta.
- 13 de 23 quedaron en q ≥ 0,95 ("resuelto" según el protocolo). Los cinco de construcción llegaron a q = 1: el testigo del generador era más débil que el modelo. Hallazgo para el método (no para el MGT): las referencias del generador no predicen el techo; hay que calibrar contra el modelo, como se hizo.

**Selección (regla fijada antes de ver otra cosa que la calibración):** los problemas no resueltos por el modelo solo (q < 0,95) y no contaminados. Salen 10: **E01, E02, E03, E06, E08, E09, E12, E14, E15, E21**. Seis son de reconciliación, tres de estructura y uno inverso. El criterio más estricto pedido (q entre 0,2 y 0,8) dejaba solo dos (E15, E21), que no bastan para estimar nada; se usa el umbral del protocolo y se declara.

Sesgo conocido: elegir por un q bajo del control en una sola corrida favorece la regresión a la media en las corridas nuevas de todos los brazos por igual. No sesga las diferencias entre brazos, que salen todas de corridas nuevas.

## Brazos

| Brazo | Texto | Archivo |
| --- | --- | --- |
| control | Ninguno | |
| placebo | Método genérico de igual extensión (el de E1) | brazos/placebo.md |
| mgt_v06 | MGT v0.6 tal como se probó en E1 | brazos/mgt_v06.md |
| mgt_v07 | Borrador v0.7 (modelo/versiones/v0.7-borrador.md sin la nota de borrador) | brazos/mgt_v07.md |

Instrucciones comunes: brazos/instrucciones.md. Novedades frente a E1: tope de 25 minutos por corrida y traza obligatoria para los cuatro brazos.

**Réplicas:** 1 por celda (10 problemas × 4 brazos = 40 corridas), todas en paralelo, en el mismo momento. Es lo que cabe con rigor antes de las 7:30 de Dan. Con una réplica la varianza dentro de celda se confunde con la del problema; se declara.

## Traza de adherencia

Cada resolutor, del brazo que sea, escribe `traza.md` con una tabla: `n | qué hice | sobre qué (dato, supuesto, modelo, medición, objetivo u otro) | qué cambió en lo que pienso`. El vocabulario es neutral a propósito: pedir componentes del MGT enseñaría el MGT al control. La lectura se hace después, clasificando cada paso en operaciones del MGT (por ejemplo IS-06 "fijar un lado y predecir el otro", FF-01, TR-09) sin ver el brazo. Límite: un resolutor MGT puede escribir el vocabulario del MGT en su traza y delatar el brazo; se registra cuántas trazas lo hacen.

## Métrica

- **Principal:** q de la corrida (último envío válido; 0 si no hay envío válido). Efecto = diferencia pareada por problema, media con IC 95 % por bootstrap sobre problemas (10 000 remuestreos, semilla 2).
- **Secundaria:** m = ln(−ln q), con q recortado a [1e−4, 1−1e−4]. Para los problemas de predicción es el logaritmo del error escalado; quita el techo. Efecto = m(control o comparado) − m(brazo), positivo si el brazo es mejor.
- **Exploratorias:** número de envíos, CRPS en los de predicción, contenido de la traza.

## Predicciones selladas

| # | Comparación | Predicción |
| --- | --- | --- |
| H1 | mgt_v07 − control, q | Media entre −0,02 y +0,03; el IC 95 % incluye 0 |
| H2 | mgt_v07 − mgt_v06, q, en los seis de reconciliación (E01, E02, E03, E06, E08, E09) | Media ≥ 0; el IC incluye 0 (probabilidad de excluirlo menor que 0,2) |
| H3 | placebo − control, q | El IC incluye 0 |
| H4 | mgt_v06 − control, q | El IC incluye 0 (repite E1) |
| H5 | Traza, seis de reconciliación | El paso "fijar un lado y predecir el otro" aparece en al menos 3 de 6 trazas de mgt_v07 y en a lo sumo 2 de 6 de cada otro brazo |
| H6 | Envíos | La media de envíos de mgt_v07 no supera a la del control en más de 0,3 |

Una predicción refutada se reporta como refutada. Lo que no esté en esta tabla es exploratorio.

## Aislamiento

Igual que E1: cada corrida en /tmp/e2/r<hex> con solo la mitad pública; envíos por e2-enviar; claves en /home/user/.e2k (700) con un vigía que registra lecturas en acceso.log; mis propias lecturas en eventos_propios.log. La asignación corrida → brazo vive en .e2k/asignacion.jsonl.
