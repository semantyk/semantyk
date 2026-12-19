# Problema E04 — Dos métodos para un trazador

Se mide la concentración `c` (µg/L) de un trazador en agua con dos métodos de laboratorio. Cada muestra se analizó con ambos.

- **Método M** (fluorimétrico): lectura en unidades de señal. Es muy repetible (error aleatorio relativo de alrededor de 0,4 %) y su respuesta crece con `c`, pero **no se garantiza que sea proporcional** en todo el rango; nunca se calibró a concentraciones altas.
- **Método N** (de referencia): lectura en µg/L, **sin sesgo y lineal** (lectura = `c` + error), pero con un error aleatorio **aditivo** de desviación estándar constante y grande (no se da su valor): domina a concentraciones bajas. Puede dar lecturas negativas.

Archivos:

- `patrones.csv` (`c_patron,lectura_M,lectura_N`): 8 patrones de concentración conocida exactamente (cada uno medido dos veces), todos en el rango bajo.
- `muestras_campo.csv` (`muestra,lectura_M,lectura_N`): 250 muestras de campo, de concentración desconocida, que cubren todo el rango de interés.
- `zona_x.csv` (`id,lectura_M,lectura_N`): 40 muestras ocultas con sus dos lecturas.

## Tarea

Predice la concentración **verdadera** `c` de cada una de las 40 muestras de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 40 claves `id` de `zona_x.csv` (`"x01"`, …, `"x40"`) y números finitos (µg/L).
- `"sd"`: objeto con las mismas 40 claves; tu desviación estándar (> 0, en µg/L) para cada predicción.
- `"nota"`: texto de hasta 600 caracteres: qué concluiste de cada método y cómo combinaste las lecturas. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"x01": 12.5, "x02": 830.0, …}, "sd": {"x01": 0.3, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − c| / c` sobre las 40 muestras; `q = exp(−ē / 0,15)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
