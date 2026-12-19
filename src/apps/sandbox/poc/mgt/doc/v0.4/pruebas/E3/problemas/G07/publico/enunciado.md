# Problema G07 — Dos métodos de conteo que no cuadran

En una red de 62 parcelas de humedal vive una especie de rana. En cada parcela hay una población **cerrada** de `N` individuos (no cambia entre visitas de una misma parcela). Se usaron dos métodos de conteo:

- **Método A**: conteo visual a lo largo de un transecto fijo.
- **Método B**: conteo de individuos distintos identificados en grabaciones acústicas nocturnas.

Ningún método detecta a todos los individuos: cada uno cuenta, en promedio, una fracción de `N`, y esa fracción puede depender de las condiciones de la parcela o de la visita. Cada conteo tiene además ruido de muestreo (aproximadamente Poisson, con una pequeña variación adicional entre visitas).

## Datos (`publico/`)

- `sitios.csv` (`sitio,cobertura,tipo`): `cobertura` es la cobertura vegetal de la parcela (0 = abierta, 1 = muy cerrada), fija para cada parcela. `tipo` es `censo` (10 parcelas), `muestreo` (40) u `objetivo` (12).
- `visitas.csv` (`sitio,visita,viento,conteo_A,conteo_B`): una fila por visita; `viento` es la intensidad del viento durante la visita (0 = calma, 1 = viento fuerte). Una celda vacía significa que ese método no se aplicó en esa visita.
  - Parcelas `censo` y `muestreo`: 3 visitas con ambos métodos.
  - Parcelas `objetivo` `z01`–`z06`: 2 visitas, solo método A. Parcelas `z07`–`z12`: 2 visitas, solo método B.
- `censo.csv` (`sitio,N`): en las 10 parcelas `censo` se hizo un censo exhaustivo (captura y marcado completo), así que su `N` es exacto. Esas parcelas se eligieron por ser accesibles: cobertura baja y visitas con poco viento.

## Tarea

Estima el tamaño **verdadero** `N` de la población en cada una de las 12 parcelas `objetivo` (`z01`, …, `z12`), con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `"z01"`, …, `"z12"` y números finitos (tu estimación de `N`).
- `"sd"`: objeto con las mismas 12 claves; cada valor es tu desviación estándar (> 0) para esa estimación.
- `"nota"`: texto de hasta 600 caracteres: qué concluiste de cada método y cómo los reconciliaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"z01": 1234.0, "z02": 987.5, …, "z12": 2100.0}, "sd": {"z01": 150.0, …, "z12": 90.0}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|N_pred − N_real| / N_real` en las 12 parcelas; `q = exp(−ē / 0,50)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
