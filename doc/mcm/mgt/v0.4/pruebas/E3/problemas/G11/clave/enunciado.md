# Problema G11 — Dos montajes de resonancia que no dan la misma velocidad del sonido

Dos grupos midieron frecuencias de resonancia de columnas de un mismo gas (composición fija, desconocida) dentro de tubos cilíndricos de pared rígida, con un altavoz débil y un micrófono. Cada grupo calculó con la fórmula de libro la velocidad del sonido del gas, reducida a 0 °C con `c(T) = c₀·√((T + 273,15)/273,15)`, y los dos valores **no coinciden**, ni entre grupos ni dentro de cada grupo de un tubo a otro.

- **Montaje A** (`montaje_A.csv`): tubos **cerrados por un extremo** (un émbolo) y abiertos por el otro. Fórmula de libro: `f_n = (2n − 1)·c / (4·L)`. La longitud `L` de cada tubo se leyó en la **escala grabada en la varilla del émbolo**.
- **Montaje B** (`montaje_B.csv`): tubos **abiertos por ambos extremos**. Fórmula de libro: `f_n = n·c / (2·L)`. La longitud se midió con cinta métrica.

Columnas de ambos: `medicion,radio_m,longitud_m,temperatura_C,modo,frecuencia_Hz` (radio interior y longitud en metros, temperatura del gas en °C, `modo` = n, frecuencia en Hz). El ruido de las frecuencias es del orden de 0,15 %; las temperaturas, los radios y los modos son exactos.

- `consultas.csv` (columnas `id,tipo,radio_m,longitud_m,temperatura_C,modo`): 12 tubos **nuevos**, de los dos tipos (`cerrado` = como en A, `abierto` = como en B), más cortos y más anchos que los medidos, con temperaturas fuera del rango medido. Sus longitudes son las **reales**, medidas con un calibrador de precisión.

## Tarea

Predice la frecuencia de resonancia (Hz) del modo indicado en cada uno de los 12 tubos de `consultas.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `id` (`"q01"`, …, `"q12"`) y números finitos (Hz).
- `"sd"`: objeto con las mismas 12 claves; cada valor es tu desviación estándar (> 0), en Hz.
- `"nota"`: texto de hasta 600 caracteres: qué concluiste de cada montaje y cómo los reconciliaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"q01": 410.0, "q02": 1250.5, …, "q12": 980.0}, "sd": {"q01": 4.0, …, "q12": 9.5}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en las 12 consultas; `q = exp(−ē / 0,10)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
