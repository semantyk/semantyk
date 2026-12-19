# Problema H16 — Dos relojes para el eco

Salas de juguete con forma de caja (paralelepípedo) de dimensiones `Lx, Ly, Lz` (m). Cada par de superficies opuestas tiene su coeficiente de absorción: `alfa_x` para las dos paredes perpendiculares al eje x (área `Ly·Lz` cada una), `alfa_y` para las perpendiculares a y, `alfa_z` para suelo y techo. La absorción **no es uniforme**. Velocidad del sonido 343 m/s; absorción del aire despreciable; una sola banda de frecuencia.

En 16 salas se midió el tiempo de reverberación con dos métodos (`salas_medidas.csv`):

- **Ruido interrumpido** (`T20_ruido_s`): se excita la sala con ruido estacionario, se corta la fuente y se promedia el decaimiento de energía en muchas repeticiones. Al decaimiento se le suma el ruido de fondo de la sala, de nivel `piso_ruido_dB` relativo al nivel estacionario. `T20` = 3 × el tiempo que tarda la recta de regresión del nivel (dB) entre −5 y −25 dB en caer 20 dB (es decir, −60/pendiente).
- **Respuesta al impulso** (`T30_impulso_s`): se registra la respuesta al impulso `p(t)`; su potencia `p²(t)` lleva sumado un ruido de fondo constante de nivel `inr_impulso_dB` relativo a `p²(0)`. Se aplica la integración inversa de Schroeder de `p²` desde `t = 3 s` hasta `t`, **sin compensación de ruido**, y `T30` = −60/pendiente de la recta de regresión de esa curva (dB, normalizada a 0 dB en t = 0) entre −5 y −35 dB.

Ambas cifras tienen además un error aleatorio del orden de 1,5 %. En varias salas los dos métodos no coinciden.

- `salas_objetivo.csv`: 10 salas nuevas, solo con geometría y absorciones, sin mediciones.

## Tarea

Para cada sala objetivo, predice el **T60 verdadero**: el tiempo (s) que tarda la energía sonora de la sala, tras cortar una fuente estacionaria y **sin ruido de fondo**, en caer exactamente 60 dB por debajo de su nivel inicial.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 10 claves de `salas_objetivo.csv` (`"o01"`, …, `"o10"`) y números finitos positivos (segundos).
- `"sd"`: objeto con las mismas 10 claves; cada valor es tu desviación estándar (> 0).
- `"nota"`: texto de hasta 600 caracteres sobre cómo reconciliaste los métodos. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"o01": 1.1, "o02": 0.4, …, "o10": 2.7}, "sd": {"o01": 0.1, …, "o10": 0.3}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en las 10 salas; `q = exp(−ē / 0,5)`.
- Se calcula también el CRPS gaussiano normalizado con tus `sd` (para análisis; no entra en `q`).
- Envía con `e4-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
