# H06 — Flujo y velocidades en un hueco de datos de una autopista de juguete

Un tramo sintético de autopista de **3 carriles en un solo sentido**, sin entradas ni salidas, se observó durante un día completo (00:00 a 24:00) en intervalos de 10 minutos (`intervalo` 0 = 00:00–00:10, …, 143 = 23:50–24:00). Dos sistemas miden el mismo punto:

- **Lazos inductivos** (uno por carril): un registro por cada detección, con su velocidad y una longitud estimada del vehículo. Los lazos **no funcionaron de 17:00 a 20:00** (intervalos 102 a 119): en ese periodo no hay registros de lazo.
- **Cámara** que cubre los 3 carriles: un registro por cada vehículo que el sistema de visión logró detectar, con su velocidad estimada. Funcionó todo el día.

Ninguno de los dos sistemas es perfecto, y sus fallos no se documentan: hay que inferirlos de los datos.

## Datos (en `publico/`)

- `lazo.csv`: `intervalo, inicio, carril, velocidad_kmh, longitud_m`.
- `camara.csv`: `intervalo, inicio, velocidad_kmh`.
- `aforo_manual.csv`: conteo manual exacto (todos los carriles) del número de vehículos que pasaron en unos pocos intervalos.
- Datos del día: amanecer a las 06:53 y puesta de sol a las 18:51.

## Qué estimar

Para el periodo sin lazos (17:00 a 20:00):

1. `h0` … `h5`: el **número verdadero de vehículos** (3 carriles) que pasaron en cada media hora: `h0` = 17:00–17:30, `h1` = 17:30–18:00, …, `h5` = 19:30–20:00.
2. `v0` … `v7`: la **distribución verdadera de velocidades** de todos los vehículos que pasaron de 17:00 a 20:00, como fracción de vehículos en cada intervalo de velocidad (km/h): `v0` [0, 15), `v1` [15, 30), `v2` [30, 45), `v3` [45, 60), `v4` [60, 75), `v5` [75, 90), `v6` [90, 105), `v7` [105, ∞). Deben sumar 1 (se acepta ±0,03 y se renormalizan).

## Formato de respuesta

Un archivo JSON con:

```json
{"y":  {"h0": 900.0, "h1": 950.0, "h2": 800.0, "h3": 850.0, "h4": 700.0, "h5": 650.0,
        "v0": 0.05, "v1": 0.10, "v2": 0.15, "v3": 0.20, "v4": 0.20, "v5": 0.15, "v6": 0.10, "v7": 0.05},
 "sd": {"h0": 50.0, "...": 0, "v7": 0.01},
 "nota": "hasta 600 caracteres sobre el método"}
```

(valores inventados). `y` y `sd` deben traer las 14 claves, con `y ≥ 0` y `sd > 0` (`sd` es tu desviación estándar para cada estimación).

## Calificación

Puntuación continua en [0, 1] (más alta es mejor) que combina, a partes iguales, el error relativo medio de los seis conteos y la distancia entre tu distribución de velocidades y la verdadera. La `sd` no entra en la puntuación principal.

Envía con `e4-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último**. La retroalimentación solo dice si el formato es válido.
