# Problema G10 — Dos bitácoras de tránsito que no cuadran

Un camión de reparto hace el trayecto entre dos almacenes, **A** y **B**, en ambos sentidos. Cada almacén anota en su propia bitácora la hora de salida y la de llegada de cada envío, **cada una con el reloj del almacén donde ocurre el evento**: la salida, con el reloj del almacén de origen; la llegada, con el reloj del almacén de destino.

- Los dos relojes no se sincronizaron entre sí durante el periodo. El reloj de **A** se toma como referencia.
- Los envíos usan siempre el mismo camión y la misma carretera; el tiempo de tránsito **verdadero** depende de la carga transportada (y de ruido de tráfico), pero no del sentido ni de la fecha.
- La carga de cada envío está bien medida.

## Datos (`publico/`)

- `bitacora_AB.csv` y `bitacora_BA.csv` (columnas `envio,carga_t,salida_reloj_origen,llegada_reloj_destino`): envíos de A→B y de B→A durante unos 25 días. Tiempos en **minutos** desde el inicio del periodo, cada uno según el reloj indicado; `carga_t` en toneladas.
- `consultas.csv` (columnas `id,sentido,carga_t,salida_reloj_A`): 12 envíos futuros (días 30 a 42 aproximadamente), con su sentido, su carga y el instante de salida expresado en el **reloj de A** (aunque el envío salga de B).

## Tarea

Para cada consulta, predice el **tiempo de tránsito que quedará registrado**, es decir, `llegada_reloj_destino − salida_reloj_origen` tal como lo calcularía alguien con las dos bitácoras, en minutos, con su incertidumbre. Predice el valor esperado (sin el ruido de tráfico de ese envío concreto).

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `id` de `consultas.csv` (`"q01"`, …, `"q12"`) y números finitos (minutos).
- `"sd"`: objeto con las mismas 12 claves; cada valor es tu desviación estándar (> 0).
- `"nota"`: texto de hasta 600 caracteres: qué concluiste y cómo reconciliaste las bitácoras. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"q01": 111.0, "q02": 98.5, …, "q12": 140.2}, "sd": {"q01": 1.5, …, "q12": 2.0}, "nota": "…"}`

## Calificación

- `ē` = media de `|y_pred − y_real|` en las 12 consultas, dividida entre la media de `|y_real|`; `q = exp(−ē / 0,05)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
