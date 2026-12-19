# Problema E02 — Dos estaciones, una serie

Dos estaciones meteorológicas vecinas registran durante 730 días (`dia = 0..729`) la temperatura media diaria de un mismo sitio (°C). Las dos ven la misma serie verdadera `s(dia)`, pero con sensores distintos, y **ninguna está garantizada como exacta**.

- `estaciones.csv` (columnas `dia,A,B`; celda vacía = sin dato):
  - Estación **A**: casi completa; ruido aleatorio pequeño (del orden de 0,05 °C).
  - Estación **B**: ruido aleatorio del orden de 0,15 °C y muchos **huecos** (bloques de días sin dato).
- `referencias.csv` (columnas `dia,valor_patron`): 5 días en que un técnico visitó el sitio con un termómetro patrón; ese valor es el verdadero con error despreciable (≈ 0,03 °C). En esos días midieron ambas estaciones.
- `zona_x.csv` (columnas `id,dia`): 40 días ocultos. En todos ellos B no tiene dato.

## Tarea

Predice la temperatura **verdadera** `s(dia)` en los 40 días de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 40 claves `id` de `zona_x.csv` (por ejemplo `"d017"`) y números finitos (°C).
- `"sd"`: objeto con las mismas 40 claves; tu desviación estándar (> 0, en °C) para cada predicción.
- `"nota"`: texto de hasta 600 caracteres: qué concluiste de cada estación y cómo las reconciliaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"d017": 14.2, "d033": 15.0, …}, "sd": {"d017": 0.3, …}, "nota": "…"}`

## Calificación

- `ē` = error absoluto medio `|y_pred − s|` en °C sobre los 40 días; `q = exp(−ē / 0,8)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
