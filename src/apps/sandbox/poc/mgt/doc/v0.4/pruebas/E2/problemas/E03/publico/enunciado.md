# Problema E03 — Dos encuestas que no cuentan lo mismo

Un país tiene 50 regiones (`R01`…`R50`). Se quiere el **total de personas ocupadas** por región según la **definición amplia** (la de la encuesta de hogares, abajo). Hay tres fuentes, que no miden exactamente lo mismo:

- `encuesta_hogares.csv` (`region,ocupados`) — **25 regiones**. Cuenta como ocupada a toda persona que trabajó al menos una hora en la semana de referencia, **incluidas** las personas cuyo único trabajo es la producción agropecuaria para el autoconsumo del hogar. Esta es la definición objetivo. Error muestral relativo de alrededor de 1,5 %.
- `encuesta_establecimientos.csv` (`region,ocupados`) — **las 50 regiones**. Usa una definición estricta que **excluye** a quienes solo producen para autoconsumo agropecuario; todo lo demás se cuenta igual. Error relativo de alrededor de 0,4 %.
- `padron_autoconsumo.csv` (`region,productores_autoconsumo`) — **12 regiones**. Registro administrativo de las personas cuyo único trabajo es la producción agropecuaria para autoconsumo (justamente el grupo en que difieren las dos encuestas). Error relativo de alrededor de 2 %.
- `regiones.csv` (`region,poblacion,frac_rural,ingreso_mediano`): características de cada región (ingreso en miles por mes), sin error.
- `zona_x.csv` (`id`): las 25 regiones **sin** encuesta de hogares.

Las tres fuentes se refieren al mismo periodo.

## Tarea

Predice el total de ocupados según la **definición amplia** en las 25 regiones de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 25 claves de `zona_x.csv` (por ejemplo `"R07"`) y números finitos (personas).
- `"sd"`: objeto con las mismas 25 claves; tu desviación estándar (> 0, en personas) para cada predicción.
- `"nota"`: texto de hasta 600 caracteres: cómo reconciliaste las definiciones. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"R07": 152000, "R09": 88000, …}, "sd": {"R07": 2000, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` sobre las 25 regiones; `q = exp(−ē / 0,10)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
