# Problema M11 — Dos observables, un mecanismo

Un sistema responde de forma estacionaria a un parámetro de control `x` (x > 0). En cada valor de `x` se registran dos observables, `y` (y > 0) y `z` (z puede tener cualquier signo), que provienen del mismo mecanismo subyacente.

- `regimen_bajo.csv`: 40 mediciones (columnas `x,y,z`) con valores pequeños de `x`.
- `regimen_alto.csv`: 40 mediciones (columnas `x,y,z`) con valores grandes de `x`.
- `y` y `z` tienen cada uno un ruido relativo aproximado de 1 %.
- `zona_x.csv`: 25 valores de `x` (columna `x`) situados entre ambos regímenes, donde no hay mediciones.

## Tarea

Predice `y` en los 25 valores de `zona_x.csv`.

## Respuesta

Un archivo CSV con encabezado `x,y` y exactamente 25 filas, una por cada `x` de `zona_x.csv` (los mismos valores de `x`, en cualquier orden). Los valores de `y` deben ser números finitos.

## Calificación

- Se mide el error relativo medio `|y − y_real| / |y_real|` en los 25 puntos, contra el valor sin ruido.
- q = max(0, 1 − error relativo medio).
- La retroalimentación de cada envío solo indica si el formato es válido; no informa del error.
- Cuenta el **último** envío válido. Presupuesto: 12 envíos.
