# Problema E07 — Enfriamiento: el principio y el final

Un cuerpo sólido homogéneo, con un exceso de temperatura inicial uniforme respecto de su entorno, se deja enfriar en un ambiente de temperatura constante. Un sensor en la **superficie** del cuerpo registra la magnitud `y(t) > 0`, el exceso de temperatura respecto del ambiente, en función del tiempo `t` (unidades arbitrarias, `t = 0` al empezar el enfriamiento). No se conocen la forma, el tamaño ni las propiedades del cuerpo, ni el valor inicial del exceso.

## Datos

- `corto.csv`: 14 mediciones a tiempos muy cortos (columnas `t,y`).
- `largo.csv`: 14 mediciones a tiempos largos (columnas `t,y`).
- `zona_x.csv`: 14 tiempos intermedios (columna `t`), sin mediciones.

Todas las mediciones tienen un error aleatorio relativo independiente de aproximadamente 0,3 % (desviación estándar). No hay errores sistemáticos.

## Tarea

Predice `y(t)` en los 14 tiempos de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 14 claves, los valores de `zona_x.csv` escritos como texto tal como aparecen en el archivo, y como valores números finitos.
- `"sd"`: objeto con las mismas 14 claves; cada valor es la desviación estándar (> 0) que atribuyes a tu predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué modelo usaste y qué concluiste del cuerpo. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"13.972": 1.0, …}, "sd": {"13.972": 0.1, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los 14 puntos, contra el valor verdadero del sistema (sin ruido).
- `q = exp(−ē / 0,15)`. Se informa aparte el CRPS gaussiano de tus `sd` (no entra en `q`).
- Envía con `e2-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último** válido. La retroalimentación solo dice si el formato es válido.
