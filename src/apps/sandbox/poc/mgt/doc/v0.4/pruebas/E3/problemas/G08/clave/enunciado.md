# Problema G08 — Flujo lento y flujo rápido en un lecho poroso

Un fluido atraviesa una columna rellena de un medio poroso. Se mide la caída de presión `Δp` (columna `caida_presion`, kPa) en función del caudal `q` (columna `caudal`, L/min, fijado con exactitud). `Δp` es una función suave, positiva y creciente de `q`, con `Δp(0) = 0`.

Dos laboratorios midieron la **misma columna**, cada uno en su rango de caudal y con ruido aleatorio del orden de 1 % de la lectura:

- `lab_lento.csv`: 30 mediciones a caudal bajo. Este laboratorio usa la teoría de flujo lento (Darcy), `Δp = a·q`, y reporta que la ajusta bien.
- `lab_rapido.csv`: 30 mediciones a caudal alto. Este laboratorio usa la teoría de flujo inercial (Forchheimer), `Δp = α·q + β·q²`, y también reporta que la ajusta bien.

Cada teoría pretende describir la columna, pero los coeficientes lineales que obtienen los dos laboratorios no concuerdan, y ninguno de los dos ajustes predice bien los datos del otro.

`consulta.csv` (`id,caudal`) trae 12 caudales: ocho entre los dos rangos medidos, dos por debajo del rango lento y dos por encima del rango rápido.

## Tarea

Predice la caída de presión **verdadera** `Δp` (sin ruido) en los 12 caudales de `consulta.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `"z01"`, …, `"z12"` y números finitos.
- `"sd"`: objeto con las mismas 12 claves; cada valor es tu desviación estándar (> 0).
- `"nota"`: texto de hasta 600 caracteres: qué modelo usaste y cómo reconciliaste a los dos laboratorios. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"z01": 0.03, "z02": 0.08, …, "z12": 5400.0}, "sd": {"z01": 0.001, …, "z12": 60.0}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|Δp_pred − Δp_real| / Δp_real` en los 12 caudales; `q = exp(−ē / 0,12)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
