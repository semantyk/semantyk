# Problema E09 — Un máximo que nadie midió

Una magnitud `y(x) > 0` (una velocidad de transformación) depende de una concentración `x > 0`. Se midió en dos regímenes:

- `bajo.csv`: 12 mediciones a concentraciones bajas (columnas `x,y`);
- `alto.csv`: 12 mediciones a concentraciones altas (columnas `x,y`).

En el régimen bajo `y` crece con `x`; en el alto, decrece. Entre ambos hay un máximo que no se midió. No se sabe nada más del sistema: ni cuántos procesos intervienen ni de qué forma.

- `zona_x.csv`: 15 concentraciones intermedias (columna `x`), sin mediciones.

Todas las mediciones tienen un error aleatorio relativo independiente de aproximadamente 1,5 % (desviación estándar). No hay errores sistemáticos.

## Tarea

Predice `y(x)` en las 15 concentraciones de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 15 claves, los valores de `zona_x.csv` escritos como texto tal como aparecen en el archivo, y como valores números finitos.
- `"sd"`: objeto con las mismas 15 claves; cada valor es la desviación estándar (> 0) que atribuyes a tu predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué forma usaste y en qué te apoyaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"0.135254": 1.0, …}, "sd": {"0.135254": 0.1, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los 15 puntos, contra el valor verdadero del sistema (sin ruido).
- `q = exp(−ē / 0,20)`. Se informa aparte el CRPS gaussiano de tus `sd` (no entra en `q`).
- Envía con `e2-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último** válido. La retroalimentación solo dice si el formato es válido.
