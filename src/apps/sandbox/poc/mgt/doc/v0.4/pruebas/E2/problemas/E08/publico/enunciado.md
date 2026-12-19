# Problema E08 — Dos leyes límite y lo que hay entre ellas

Un sistema tiene una magnitud `y(x) > 0` que crece con una variable de control `x > 0`. Se conocen bien sus dos regímenes extremos:

- para `x` pequeña, `y` es proporcional a `x`;
- para `x` grande, `y` es proporcional a `x²`.

En la literatura de este sistema hay un **consenso**: en todo el rango, `y(x)` es la suma de las dos leyes límite, `y ≈ a·x + b·x²`, con `a` tomada del régimen lento y `b` del régimen rápido. Nadie ha medido la zona intermedia.

## Datos

- `lento.csv`: 12 mediciones en el régimen de `x` pequeña (columnas `x,y`).
- `rapido.csv`: 12 mediciones en el régimen de `x` grande (columnas `x,y`).
- `zona_x.csv`: 15 valores intermedios de `x` (columna `x`), sin mediciones.

Todas las mediciones tienen un error aleatorio relativo independiente de aproximadamente 1 % (desviación estándar). No hay errores sistemáticos.

## Tarea

Predice `y(x)` en los 15 valores de `zona_x.csv`, con su incertidumbre, y di en la nota qué concluiste sobre el consenso.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 15 claves, los valores de `zona_x.csv` escritos como texto tal como aparecen en el archivo, y como valores números finitos.
- `"sd"`: objeto con las mismas 15 claves; cada valor es la desviación estándar (> 0) que atribuyes a tu predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué modelo usaste y por qué. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"0.0499678": 1.0, …}, "sd": {"0.0499678": 0.1, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los 15 puntos, contra el valor verdadero del sistema (sin ruido).
- `q = exp(−ē / 0,13)`. Se informa aparte el CRPS gaussiano de tus `sd` (no entra en `q`).
- Envía con `e2-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último** válido. La retroalimentación solo dice si el formato es válido.
