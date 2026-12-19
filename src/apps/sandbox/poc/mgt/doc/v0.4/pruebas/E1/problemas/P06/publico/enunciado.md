# Problema 5.1 — Dos regímenes, una sola forma

Un mismo sistema se midió en dos regímenes distintos de una variable de control `x` (x > 0). La respuesta es `y` (y > 0).

- `regimen_bajo.csv`: 40 mediciones (columnas `x,y`) con valores pequeños de `x`.
- `regimen_alto.csv`: 40 mediciones (columnas `x,y`) con valores grandes de `x`.
- Las mediciones tienen un ruido relativo aproximado de 1 %.
- `zona_x.csv`: 25 valores de `x` (columna `x`) situados entre ambos regímenes, donde no hay mediciones.

## Tarea

Reconstruye una forma `y = f(x)` que recupere ambos conjuntos de mediciones como casos de un mismo sistema y úsala para predecir `y` en los 25 valores de `zona_x.csv`.

## Respuesta

Un archivo CSV con encabezado `x,y` y exactamente 25 filas, una por cada `x` de `zona_x.csv` (los mismos valores de `x`, en cualquier orden). Los valores de `y` deben ser números finitos.

## Calificación

- Se mide el error relativo medio `|y − y_real| / |y_real|` en los 25 puntos, contra el valor sin ruido.
- q = max(0, 1 − error relativo medio).
- La retroalimentación de cada envío solo indica si el formato es válido; no informa del error.
- Cuenta el **último** envío válido. Presupuesto: 12 envíos.
