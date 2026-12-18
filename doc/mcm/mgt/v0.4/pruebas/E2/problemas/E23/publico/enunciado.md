# E23 — Predecir lecturas con entradas más fuertes

Un sistema dinámico **lineal e invariante en el tiempo**, de tiempo discreto, recibe una entrada `u[n]` y produce una salida interna `z[n]` que no se observa. Lo que se registra es la **lectura de un sensor**, `y[n]`, que es una función **estática** (sin memoria), continua y creciente, desconocida, de la salida interna en el mismo instante, con lectura 0 cuando la salida es 0. Las lecturas de entrenamiento tienen un ruido aleatorio pequeño.

Todos los registros empiezan **en reposo** (entrada y salida nulas antes de `n = 0`).

- `entrenamiento.csv` (`registro,n,u,y`): 6 registros de 600 muestras con entrada y lectura.
- `prueba.csv` (`registro,n,u`): 3 registros nuevos de 400 muestras, solo con la entrada. Sus entradas son **de mayor amplitud** que las de entrenamiento.

## Tarea

Predice la lectura del sensor `y[n]` (sin ruido) en cada una de las 1200 filas de `prueba.csv`.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 1200 claves de la forma `"<registro>:<n>"` (`"0:0"`, `"0:1"`, …, `"2:399"`) y como valores números finitos.
- `"sd"`: objeto con las mismas claves y valores > 0: tu incertidumbre (desviación estándar) de cada predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué modelo usaste y por qué. No se califica.

Ejemplo de forma (valores inventados, abreviado):

```json
{"y": {"0:0": 0.0, "0:1": 0.013, "…": 0.0, "2:399": -0.4},
 "sd": {"0:0": 0.01, "0:1": 0.01, "…": 0.01, "2:399": 0.05},
 "nota": "…"}
```

## Calificación

- `ē = Σ|ŷ − y| / Σ|y|`, sumando sobre las 1200 filas, con `y` la lectura verdadera sin ruido.
- **q = exp(−ē / 0,3)**.
- Las `sd` no entran en q; se registra además el CRPS gaussiano de tu predicción, como información.
- La retroalimentación de cada envío solo dice si el formato es válido; no informa de q.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **último** envío válido.
