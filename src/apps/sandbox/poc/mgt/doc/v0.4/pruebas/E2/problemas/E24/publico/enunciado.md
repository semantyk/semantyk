# E24 — Un sistema visto por dos ventanas distintas

Un sistema determinista tiene estado `(x, v)` con `dx/dt = v` y `dv/dt = g(x, v)`, donde `g` es una función desconocida que no depende explícitamente del tiempo. Se sabe que **el sistema conserva una cantidad** `C(x, v)` (desconocida) a lo largo de cada trayectoria. No hay forzamiento externo.

Se hicieron dos experimentos, cada uno con un instrumento distinto:

- **Experimento 1** (`experimento1.csv`, columnas `t,x`): se registró solo la **posición** `x(t)`, para `t = 0, 0,05, …, 24`, con ruido de medición pequeño. Su condición inicial se conoce (`condiciones_iniciales.json`, clave `experimento1`).
- **Experimento 2** (`experimento2.csv`, columnas `t,v`): se registró solo la **velocidad** `v(t)`, en los mismos tiempos, con ruido pequeño. **Su condición inicial no se registró.** Este experimento recorre un rango de posiciones y velocidades más amplio que el 1.

## Tarea

Para un **experimento 3** con condición inicial conocida (`condiciones_iniciales.json`, clave `experimento3`; `t = 0`), predice la posición `x(t)` y la velocidad `v(t)` en los 60 instantes de `tiempos_prediccion.csv` (`id,t`; `t = 0,5, 1,0, …, 30`).

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 120 claves: `"x:<id>"` y `"v:<id>"` para `id = 1..60`, con valores numéricos finitos.
- `"sd"`: objeto con las mismas claves y valores > 0: tu incertidumbre (desviación estándar) de cada predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué concluiste sobre la dinámica y la cantidad conservada. No se califica.

Ejemplo de forma (valores inventados, abreviado):

```json
{"y": {"x:1": 0.5, "x:2": 0.1, "…": 0.0, "v:60": -0.2},
 "sd": {"x:1": 0.01, "x:2": 0.01, "…": 0.01, "v:60": 0.05},
 "nota": "…"}
```

## Calificación

- Para cada observable `o ∈ {x, v}`: `e_o = media(|ô − o|) / RMS(o)` sobre los 60 instantes, con `o` el valor verdadero del experimento 3 (sin ruido).
- `ē = (e_x + e_v) / 2` y **q = exp(−ē / 0,8)**.
- Las `sd` no entran en q; se registra además el CRPS gaussiano de tu predicción, como información.
- La retroalimentación de cada envío solo dice si el formato es válido; no informa de q.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **último** envío válido.
