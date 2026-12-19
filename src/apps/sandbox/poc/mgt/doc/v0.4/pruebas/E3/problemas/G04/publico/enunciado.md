# Problema G04 — Dos técnicas que siguen la misma reacción

En un reactor isotérmico y bien mezclado, un reactivo **A** se transforma en un producto final **C** pasando por una especie intermedia **B**. Al inicio (t = 0) solo hay A, con concentración conocida `A0` (en `condiciones.json`, mol/L). No se añade ni se pierde materia: en todo momento `[A] + [B] + [C] = A0`.

Se siguió **la misma corrida** con dos técnicas, en rangos de tiempo distintos:

- `tecnica_1.csv` (columnas `t_min,absorbancia`): 26 lecturas de absorbancia entre t = 0 y 25 min, a una sola longitud de onda. La absorbancia es **lineal** en las concentraciones de las especies que absorben a esa longitud de onda, más una línea base constante. Los coeficientes y la línea base **no están calibrados**. Se sabe que A absorbe y que C no absorbe; de B no se sabe. Ruido aleatorio pequeño (≈ 0,3 % de la lectura inicial).
- `tecnica_2.csv` (columnas `t_min,C_molL`): 26 mediciones directas y calibradas de `[C]` (mol/L) entre t ≈ 18 y 150 min. Ruido aleatorio ≈ 0,004 · A0.
- `tiempos.csv` (columnas `id,t_min`): 10 tiempos, dentro y fuera de los rangos medidos.

Ninguna técnica mide B.

## Tarea

Predice la concentración **verdadera** `[B]` (mol/L) en los 10 tiempos de `tiempos.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 10 claves `id` de `tiempos.csv` (`"t01"`, …, `"t10"`) y números finitos.
- `"sd"`: objeto con las mismas 10 claves; cada valor es tu desviación estándar (> 0) para esa predicción.
- `"nota"`: texto de hasta 600 caracteres: qué concluiste de cada técnica y cómo las reconciliaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"t01": 0.11, "t02": 0.13, …, "t10": 0.02}, "sd": {"t01": 0.01, …, "t10": 0.005}, "nota": "…"}`

## Calificación

- `ē` = media de `|B_pred − B_real| / M` en los 10 tiempos, con `M` el mayor `B_real` entre esos 10 tiempos; `q = exp(−ē / 0,13)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
