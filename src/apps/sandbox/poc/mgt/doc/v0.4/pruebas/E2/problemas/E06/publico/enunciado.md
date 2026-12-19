# Problema E06 — Un brote visto por sus dos extremos

En una población **cerrada** de `N = 164 149` individuos (sin entradas ni salidas, mezcla homogénea, sin intervenciones ni cambios de conducta durante el brote) se propagó un contagio. Cada individuo puede pasar por la fase de **caso activo** a lo sumo una vez y, al salir de ella, no vuelve a contagiarse ni a contagiar. La magnitud de interés es `y(t)`: el número de casos activos al final del día `t` (`t` en días; el brote empezó cerca de `t = 0`).

## Datos

- `temprana.csv`: los primeros 72 días del brote (columnas `t,activos,nuevos`): `activos` es `y(t)`; `nuevos` es el número de individuos que pasaron a ser caso activo durante el día `t`. Ambos conteos tienen ruido aleatorio (algo más que el de un conteo de Poisson).
- `tamano_final.csv`: al terminar el brote se contó cuántos individuos llegaron a ser caso activo en total (columnas `N,total_final`; el total tiene un error relativo de aproximadamente 0,5 %).
- `zona_x.csv`: 20 días intermedios (columna `t`), sin datos.

## Tarea

Predice `y(t)` (casos activos) en los 20 días de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 20 claves, los días de `zona_x.csv` escritos como texto tal como aparecen en el archivo, y como valores números finitos.
- `"sd"`: objeto con las mismas 20 claves; cada valor es la desviación estándar (> 0) que atribuyes a tu predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué modelo usaste y cómo reconciliaste las fuentes. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"73": 1.0, …}, "sd": {"73": 0.1, …}, "nota": "…"}`

## Calificación

- `ē` = error absoluto medio `|y_pred − y_real|` en los 20 días, dividido por el máximo de `y_real` en la zona; `y_real` es la curva verdadera del sistema (sin ruido de conteo).
- `q = exp(−ē / 0,25)`. Se informa aparte el CRPS gaussiano de tus `sd` con la misma normalización (no entra en `q`).
- Envía con `e2-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último** válido. La retroalimentación solo dice si el formato es válido.
