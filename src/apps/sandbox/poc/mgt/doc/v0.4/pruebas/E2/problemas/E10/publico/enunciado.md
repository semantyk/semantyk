# Problema E10 — Una población en dos tramos de su historia

Una magnitud `y(t) > 0` es el tamaño de una población aislada (sin migración, sin explotación, en un ambiente constante), observada en dos tramos separados de su historia. `t` es el tiempo en unidades enteras de observación.

## Datos

- `tramo1.csv`: el tramo temprano, `t = 0..17` (columnas `t,y`).
- `tramo2.csv`: el tramo tardío, `t = 53..97` (columnas `t,y`).
- `zona_x.csv`: 20 tiempos del hueco entre ambos tramos (columna `t`), sin datos.

Cada conteo tiene un error aleatorio multiplicativo independiente de aproximadamente 3 % (desviación estándar del logaritmo). No hay errores sistemáticos.

Un análisis previo ajustó una curva logística `y = K / (1 + e^(−r(t − t0)))` a los dos tramos a la vez, por mínimos cuadrados, y obtuvo `R² = 0,993`; con ella propuso rellenar el hueco.

## Tarea

Predice `y(t)` en los tiempos de `zona_x.csv`, con su incertidumbre, y di en la nota qué concluiste del análisis previo.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 20 claves, los tiempos de `zona_x.csv` escritos como texto tal como aparecen en el archivo, y como valores números finitos.
- `"sd"`: objeto con las mismas 20 claves; cada valor es la desviación estándar (> 0) que atribuyes a tu predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué modelo usaste y por qué. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"18": 1.0, …}, "sd": {"18": 0.1, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los 20 tiempos, contra la trayectoria verdadera (sin ruido de conteo).
- `q = exp(−ē / 0,25)`. Se informa aparte el CRPS gaussiano de tus `sd` (no entra en `q`).
- Envía con `e2-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último** válido. La retroalimentación solo dice si el formato es válido.
