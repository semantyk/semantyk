# Problema G13 — Un calorímetro, dos instrumentos

Un bloque metálico dentro de un calorímetro imperfecto se calienta con una resistencia eléctrica. La sala está a temperatura ambiente constante **T_amb = 23,03 °C** (medida con exactitud); al inicio (t = 0) el bloque está en equilibrio con la sala.

Protocolo (tiempos exactos, en minutos):

| Fase | Intervalo | Potencia eléctrica nominal |
| --- | --- | --- |
| 1 | 0 ≤ t ≤ 15 | 36,4 W |
| 2 | 15 < t ≤ 35 | 0 W (resistencia apagada) |
| 3 | t > 35 | 22,0 W |

No toda la potencia eléctrica llega al bloque, y el calorímetro pierde calor hacia la sala; ni la fracción útil ni la forma de las pérdidas se conocen.

Datos:

- `termometro_A.csv` (`t_min,lectura`): termopar pegado al bloque, solo durante la fase 1, cada 0,25 min. Su respuesta es rápida y su lectura es **lineal en la temperatura**, pero su **cero y su ganancia no están calibrados** (no se conocen). Ruido ≈ 0,03.
- `sensor_B.csv` (`t_min,lectura_C`): pirómetro calibrado en °C, solo durante la fase 2, cada 0,5 min. Su escala es correcta, pero tiene un **tiempo de respuesta finito** (no especificado); antes de t = 15 apuntaba a la pared de la sala. Ruido ≈ 0,04 °C.
- `consulta.csv` (`id,t_min`): 11 instantes de la fase 3, sin mediciones.

## Tarea

Predice la temperatura **verdadera** del bloque (°C) en los 11 instantes de `consulta.csv`, con su incertidumbre.

## Respuesta

Archivo JSON con:

- `"y"`: objeto con exactamente las claves `"c01"` … `"c11"`, números finitos (°C).
- `"sd"`: objeto con las mismas claves; desviación estándar (> 0) de cada predicción.
- `"nota"`: texto de hasta 600 caracteres sobre cómo reconciliaste los instrumentos. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"c01": 40.1, "c02": 41.7, …, "c11": 55.0}, "sd": {"c01": 0.2, …, "c11": 0.9}, "nota": "…"}`

## Calificación

- `ē` = media de `|y_pred − y_real| / (y_real − T_amb)` en los 11 instantes; `q = exp(−ē / 0,06)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
