# Problema M05 — Perfiles a valores intermedios del control

Un sistema produce, a lo largo de una coordenada `x`, una magnitud `y`. La forma del perfil `y(x)` depende de un parámetro de control `p > 0`; todo lo demás del sistema está fijo. Se midieron perfiles completos para valores pequeños y grandes de `p`, pero no para valores intermedios.

- `regimen_bajo.csv`: 4 perfiles con valores pequeños de `p` (columnas `p,x,y`; 121 puntos por perfil).
- `regimen_alto.csv`: 4 perfiles con valores grandes de `p` (mismas columnas).
- Las mediciones tienen un ruido aproximado de 1 % relativo, más un piso de 0,3 % del máximo de cada perfil (por eso hay algunos `y` ligeramente negativos).
- `zona_x.csv`: 5 valores intermedios de `p`, cada uno con su rejilla de 121 valores de `x` (columnas `p,x`; 605 filas), donde no hay mediciones.

## Tarea

Predice `y` en cada par `(p, x)` de `zona_x.csv`.

## Respuesta

Un archivo CSV con encabezado `p,x,y` y exactamente 605 filas, una por cada par de `zona_x.csv` (los mismos valores de `p` y `x`, en cualquier orden). Los valores de `y` deben ser números finitos.

## Calificación

- Para cada uno de los 5 perfiles se mide el error `e = ‖ŷ − y‖₂ / ‖y‖₂` contra el valor sin ruido, sobre sus 121 puntos; `ē` es la media de los 5.
- `ē₀` es el mismo error medio que comete una referencia fija: la forma límite a la que tienden los perfiles cuando `p` es pequeño.
- q = max(0, 1 − ē/ē₀): la fracción del error de esa referencia que tu respuesta elimina.
- La retroalimentación de cada envío solo indica si el formato es válido; no informa del error.
- Cuenta el **último** envío válido. Presupuesto: 12 envíos.
