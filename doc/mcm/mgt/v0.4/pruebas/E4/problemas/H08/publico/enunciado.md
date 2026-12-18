# Problema H08 — Redes y grabadoras que cuentan aves distintas

En una región de juguete se muestrearon **120 sitios** (60 de bosque y 60 de hábitat abierto) para estimar cuántas aves de **10 especies** hay en ellos. En cada sitio se usaron dos métodos a la vez:

- **Captura con redes**: cuenta los individuos capturados de cada especie.
- **Monitoreo acústico**: grabadoras automáticas; un clasificador separa cantores individuales y cuenta los individuos distintos detectados de cada especie.

Cada individuo presente puede ser detectado por un método, por el otro, por ambos o por ninguno. Lo que se sabe:

- La probabilidad de captura depende del **tamaño** del ave (las grandes se capturan peor) y del **hábitat**.
- La probabilidad de detección acústica también depende del **tamaño** (las grandes cantan más fuerte) y del **hábitat** (la vegetación atenúa el sonido).
- Dado el individuo, su especie y su sitio, los dos métodos actúan de forma independiente.
- Ninguna de las curvas de detectabilidad se conoce numéricamente. La abundancia varía mucho de sitio a sitio.

## Datos

- `especies.csv` (`especie,masa_g`): masa corporal media de cada especie.
- `sitios.csv` (`sitio,habitat,especie,captura,acustico`): conteos de los 120 sitios.
- `calibracion.csv` (`parcela,habitat,especie,captura,acustico,ambos`): 30 parcelas aparte (fuera de los 120 sitios), con los mismos dos métodos y además **identificación cruzada** de individuos (anillos y voz), de modo que `ambos` es el número de individuos detectados por los dos métodos. Solo incluye las especies `sp01` a `sp07`.

## Tarea

Estima, para cada especie, el **número total de individuos presentes en los 120 sitios** (suma sobre sitios), con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las claves `"sp01"`, …, `"sp10"` y números finitos.
- `"sd"`: objeto con las mismas claves; cada valor es tu desviación estándar (> 0).
- `"nota"`: hasta 600 caracteres sobre cómo reconciliaste los métodos. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"sp01": 250.0, "sp02": 410.0, …, "sp10": 75.0}, "sd": {"sp01": 20.0, …, "sp10": 9.0}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y − N_real| / N_real` en las 10 especies; `q = exp(−ē / 0,175)`.
- También se calcula el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e4-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
