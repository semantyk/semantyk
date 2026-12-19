# Problema E01 — Dos instrumentos que no concuerdan

Un sistema físico tiene una magnitud `y(x) ≥ 0` que depende de una variable de control `x ≥ 0` (que se fija con exactitud). La teoría del sistema dice que

    y(x) = α · x^β,   con α > 0 y 0 < β < 1 desconocidos   (en particular, y(0) = 0).

Dos instrumentos midieron `y` en rangos de `x` que apenas se solapan, y en el solape no dan lo mismo.

- `instrumento_A.csv` (columnas `x,lectura`): 30 mediciones con `x` entre 0,6 y 4,0. El instrumento A tiene respuesta **lineal** en `y`, pero su **ganancia y su cero no están calibrados** (no se conocen). Su ruido aleatorio es pequeño (del orden de 0,3 % de `y(1)`).
- `instrumento_B.csv` (columnas `x,lectura`): 36 mediciones con `x` entre 3,4 y 12,0. El instrumento B se calibró con patrones pequeños: **para valores pequeños de `y` su lectura coincide con el valor verdadero**, pero a valores mayores su respuesta **deja de ser proporcional** (no linealidad suave, de forma no especificada). Su ruido aleatorio es del orden de 0,3 % de la lectura.
- `zona_x.csv` (columnas `id,x`): 12 valores de `x` fuera de ambos rangos (seis cerca del origen y seis por encima de 12), sin mediciones.

## Tarea

Predice el valor **verdadero** `y(x)` en los 12 puntos de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `id` de `zona_x.csv` (`"z01"`, …, `"z12"`) y números finitos como valores.
- `"sd"`: objeto con las mismas 12 claves; cada valor es tu desviación estándar (> 0) para esa predicción.
- `"nota"`: texto de hasta 600 caracteres: qué concluiste de cada instrumento y cómo los reconciliaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"z01": 0.5, "z02": 0.7, …, "z12": 31.0}, "sd": {"z01": 0.01, …, "z12": 0.4}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los 12 puntos; `q = exp(−ē / 0,12)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
