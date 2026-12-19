# Problema H07 — Dos detectores que no ven el mismo espectro

Una fuente de juguete emite partículas con un espectro de energía verdadero `s(E)`: `s_k` es el número medio de partículas emitidas en el intervalo de energía `k` (centrado en `E = k`, para `k = 1, …, 12`, en unidades arbitrarias) **por unidad de intensidad del haz y por corrida**. La dirección de emisión es isótropa: cada partícula cae, con la misma probabilidad (1/3), en una de tres bandas angulares, representadas por `cos θ ∈ {0,2; 0,5; 0,8}`.

Dos detectores, A y B, observan la misma fuente. Cada partícula es detectada (o no) por A y por B **de forma independiente, dada su energía y su ángulo**. Lo que se sabe de ellos:

- **A** tiene un umbral suave: su eficiencia sube con la energía hasta una meseta, y el umbral es más alto para trayectorias más oblicuas (`cos θ` pequeño).
- **B** pierde eficiencia al crecer la energía, y su aceptación también depende del ángulo.
- Ninguna de las dos curvas de eficiencia se conoce numéricamente.
- Ambos detectores tienen **tiempo muerto** (pierden eventos cuando la tasa total que reciben es alta). No se conocen sus parámetros.

## Datos

- `calibracion.csv` (`corrida,E,cos,nA,nB,nAB`): dos corridas de calibración a intensidad 1, con electrónica en modo lento (sin pérdidas por tiempo muerto), resueltas en energía **y ángulo**, solo para `E = 1 … 8`. `nA` y `nB` son conteos de cada detector y `nAB` las partículas vistas por ambos (coincidencias).
- `corridas.csv` (`corrida,I,E,nA,nB`): ocho corridas de producción con intensidades `I` conocidas (de 1 a 40), en las 12 energías, **sumadas sobre los ángulos** y sin coincidencias. Aquí sí hay tiempo muerto.
- `zona.csv` (`id,E`): los 12 intervalos cuyo `s_k` hay que estimar.

## Tarea

Estima el espectro verdadero `s_k` (por unidad de intensidad, sumado sobre ángulos) en los 12 intervalos, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las claves `"e01"`, …, `"e12"` de `zona.csv` y números finitos.
- `"sd"`: objeto con las mismas claves; cada valor es tu desviación estándar (> 0).
- `"nota"`: hasta 600 caracteres sobre cómo reconciliaste las fuentes. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"e01": 123.0, "e02": 98.5, …, "e12": 40.0}, "sd": {"e01": 5.0, …, "e12": 3.1}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y − s_real| / s_real` en los 12 intervalos; `q = exp(−ē / 0,175)`.
- También se calcula el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e4-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
