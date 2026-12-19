# H05 — Función de luminosidad de un cúmulo de juguete

Un cúmulo estelar sintético (todas sus estrellas a la misma distancia, así que el brillo aparente es proporcional a la luminosidad) se observó con dos instrumentos. Todas las fuentes listadas pertenecen al cúmulo (no hay estrellas de campo).

## Datos (en `publico/`)

- `catalogo_A.csv`: instrumento A, **profundo** pero de **resolución angular limitada**. Columnas `x, y` (posición en el plano del cielo, unidades arbitrarias) y `logL` (log10 de la luminosidad medida de la fuente).
- `catalogo_B.csv`: instrumento B, de **resolución muy alta** pero **menos profundo**. Mismas columnas.
- `bins.json`: 12 intervalos de `logL` (`desde` ≤ logL < `hasta`), ids `b00` … `b11`.

Los dos catálogos cubren el mismo campo. Las curvas de detección de cada instrumento, su resolución y sus errores de medida no se dan: hay que inferirlos de los datos. Puedes cruzar los catálogos por posición.

## Qué estimar

Para cada intervalo, el **número verdadero de estrellas del cúmulo** cuya luminosidad verdadera cae en ese intervalo (todas las estrellas del cúmulo, detectadas o no por cualquiera de los instrumentos).

## Formato de respuesta

Un archivo JSON con:

```json
{"y":  {"b00": 1234.0, "b01": 2345.0, "...": 0, "b11": 12.0},
 "sd": {"b00": 150.0,  "b01": 200.0,  "...": 0, "b11": 5.0},
 "nota": "hasta 600 caracteres sobre el método"}
```

(valores inventados). `y` y `sd` deben traer los 12 ids, con `y ≥ 0` y `sd > 0` (`sd` es tu desviación estándar para cada estimación).

## Calificación

Se califica con el error relativo medio entre tus `y` y los conteos verdaderos, convertido a una puntuación continua en [0, 1] (más alta es mejor). La `sd` no entra en la puntuación principal.

Envía con `e4-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último**. La retroalimentación solo dice si el formato es válido.
