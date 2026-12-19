# Problema G09 — Gránulos de tamaño distinto

Gránulos porosos cargados con un soluto se sumergen en agua al tiempo `t = 0`, y se mide la tasa de liberación del soluto por gránulo, `y(t) > 0` (unidades arbitrarias), en función del tiempo `t` (minutos, exacto). Todos los gránulos son del mismo material y se prepararon igual; solo cambia su tamaño `L` (mm). El mecanismo físico de liberación es el mismo en todos.

`mediciones.csv` (`L,t,y`) trae dos series, con ruido aleatorio del orden de 1,5 % de la lectura:

- 35 mediciones con gránulos de `L = 1,0`, a tiempos cortos.
- 35 mediciones con gránulos de `L = 3,0`, a tiempos más largos.

Las dos curvas `y(t)` no se parecen: difieren en la altura, en la posición del máximo y en la forma de la caída.

`consulta.csv` (`id,L,t`) trae 12 tiempos para gránulos de `L = 8,0`, un tamaño que nunca se midió.

## Tarea

Predice la tasa de liberación **verdadera** `y` (sin ruido) para `L = 8,0` en los 12 tiempos de `consulta.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `"z01"`, …, `"z12"` y números finitos positivos.
- `"sd"`: objeto con las mismas 12 claves; cada valor es tu desviación estándar (> 0).
- `"nota"`: texto de hasta 600 caracteres: qué relación encontraste entre las dos series y cómo la usaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"z01": 0.4, "z02": 0.9, …, "z12": 0.05}, "sd": {"z01": 0.02, …, "z12": 0.004}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los 12 tiempos; `q = exp(−ē / 0,65)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
