# Problema G01 — Dos sensores que se curvan distinto

Una magnitud física `y > 0` (por ejemplo, la concentración de un gas inerte en una cámara de ensayo) se mide a la vez con dos sensores colocados en el mismo punto. Ninguno de los dos responde de forma lineal, y cada uno se curva a su manera. La teoría de cada sensor da la forma de su respuesta, con parámetros desconocidos:

- **Sensor A** (de tipo logarítmico, se satura): `lectura_A = a1 · ln(1 + y / a2)`, con `a1 > 0`, `a2 > 0`.
- **Sensor B** (de tipo adsorción, pasa por cero y también se satura): `lectura_B = b1 · y / (1 + y / b2)`, con `b1 > 0`, `b2 > 0`.

Cada lectura tiene además ruido aleatorio multiplicativo, independiente entre sensores y entre mediciones.

## Datos

- `patrones.csv` (columnas `y,lectura_A,lectura_B`): 6 patrones con `y` **conocido**, todos pequeños (`y` entre 0,5 y 2). Las lecturas de los patrones se tomaron con un procedimiento más rápido y son más ruidosas (del orden de 2 % por lectura).
- `muestras.csv` (columnas `id,lectura_A,lectura_B`): 44 muestras con `y` **desconocido**, en un rango mucho más amplio. Aquí el ruido de cada lectura es del orden de 0,4 %.
- `objetivo.csv` (columna `id`): los `id` de las muestras cuyo `y` hay que predecir.

Si calibras cada sensor solo con los patrones, A y B dan valores muy distintos para la misma muestra a `y` alto.

## Tarea

Predice el valor **verdadero** `y` de cada muestra listada en `objetivo.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las claves `id` de `objetivo.csv` y números finitos como valores.
- `"sd"`: objeto con las mismas claves; cada valor es tu desviación estándar (> 0) para esa predicción.
- `"nota"`: texto de hasta 600 caracteres: qué concluiste de cada sensor y cómo los reconciliaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"m01": 12.5, "m02": 40.0, …}, "sd": {"m01": 0.3, "m02": 1.1, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` sobre las muestras de `objetivo.csv`; `q = exp(−ē / 0,45)`.
- Se calcula también el CRPS gaussiano normalizado con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
