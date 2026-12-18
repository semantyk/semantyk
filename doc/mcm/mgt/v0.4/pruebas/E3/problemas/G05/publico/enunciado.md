# Problema G05 — El laboratorio y los estanques

Una especie de alga crece a una tasa que depende **solo de la temperatura instantánea del agua**: `g(T)` (1/día), igual para todos los individuos. Se tienen dos fuentes que, a primera vista, no cuentan la misma historia:

- `laboratorio.csv` (columnas `T_C,tasa_dia`): 20 cultivos individuales mantenidos a temperatura constante y exacta entre 10 y 14 °C. Cada lectura es `g(T)` con ruido multiplicativo de alrededor de 15 %.
- `estanques.csv` (columnas `estanque,T_media_C,amplitud_C,tasa_dia`): 30 estanques al aire libre. En cada uno, la temperatura del agua oscila cada día de forma **sinusoidal** alrededor de `T_media_C`, con amplitud `amplitud_C` (registrada por un sensor: `T(t) = T_media + amplitud · sen(2πt/1 día)`). La tasa reportada es el crecimiento **medio** de la población del estanque durante muchos días. En campo, además, la tasa está reducida por un **factor de eficiencia desconocido**, constante e igual en todos los estanques (luz, nutrientes). Ruido multiplicativo de alrededor de 4 %.
- `consultas.csv` (columnas `id,tipo,T_C_o_T_media_C,amplitud_C`): 10 consultas. Las de `tipo = individual` (`i01`–`i04`) piden `g(T)` a temperatura constante `T`. Las de `tipo = estanque` (`e01`–`e06`) piden la tasa media de campo de un estanque nuevo con esa temperatura media y esa amplitud (con la misma eficiencia de campo).

## Tarea

Predice el valor **verdadero** (sin ruido) de cada consulta, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 10 claves `id` de `consultas.csv` y números finitos.
- `"sd"`: objeto con las mismas 10 claves; cada valor es tu desviación estándar (> 0).
- `"nota"`: texto de hasta 600 caracteres: qué concluiste de cada fuente y cómo las reconciliaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"i01": 0.5, …, "e06": 0.9}, "sd": {"i01": 0.05, …, "e06": 0.1}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en las 10 consultas; `q = exp(−ē / 0,12)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
