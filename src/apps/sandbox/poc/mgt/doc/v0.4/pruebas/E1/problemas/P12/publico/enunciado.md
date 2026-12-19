# Problema M06 — Espera a cargas intermedias

Un sistema recibe unidades que llegan de una en una. Cada unidad necesita un tiempo de proceso. La magnitud `y` es el tiempo medio que una unidad espera desde que llega hasta que empieza su proceso, en estado estacionario.

La carga `ρ` se controla escalando el ritmo de llegadas: a carga `ρ`, la separación entre dos llegadas consecutivas es `U/ρ`, y la duración del proceso de cada unidad es `V`. En las unidades usadas, `E[U] = E[V] = 1` (medias poblacionales), de modo que `ρ = E[V]/E[U/ρ]`.

- `regimen_bajo.csv`: `y` medida a 4 cargas bajas (`ρ ≤ 0,15`), columnas `rho,y`.
- `regimen_alto.csv`: `y` medida a 4 cargas altas (`ρ ≥ 0,90`), mismas columnas.
- Cada `y` se estimó observando 10⁷ unidades consecutivas del sistema en marcha; un `0` significa que ninguna esperó.
- `muestra_u.csv`: 200 valores observados de `U` (columna `u`).
- `muestra_v.csv`: 200 valores observados de `V` (columna `v`).
- `zona_x.csv`: 11 cargas intermedias (columna `rho`), donde no hay mediciones.

## Tarea

Predice `y` en las 11 cargas de `zona_x.csv`.

## Respuesta

Un archivo CSV con encabezado `rho,y` y exactamente 11 filas, una por cada carga de `zona_x.csv` (los mismos valores, en cualquier orden). Los valores de `y` deben ser números finitos y no negativos.

## Calificación

- En cada carga se mide `e = |ln((ŷ + 0,001) / (y + 0,001))|` contra el valor verdadero (estimado con mucha mayor precisión que los datos); `ē` es la media de las 11. Para errores pequeños `e` es el error relativo.
- q = max(0, 1 − ē).
- La retroalimentación de cada envío solo indica si el formato es válido; no informa del error.
- Cuenta el **último** envío válido. Presupuesto: 12 envíos.
