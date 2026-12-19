# Problema G15 — Dos estaciones, dos vidas útiles

Una fábrica produce un componente electromecánico y quiere conocer la distribución de su **vida útil** (horas de funcionamiento hasta la falla) tal como sale de la línea de producción. Hay registros de dos estaciones, y sus histogramas de fallas parecen de productos distintos: la estación A ve sobre todo vidas cortas y la estación B, vidas largas. Parte del equipo de calidad sospecha que la estación B recibió un lote diferente.

- **Estación A** (banco de pruebas): tomó **3000** unidades nuevas de la línea y las hizo funcionar hasta **390 h**, cuando se detuvo la prueba. `estacion_A.csv` (`unidad,horas_falla`) lista las **441** que fallaron antes de 390 h; las otras **2559** seguían funcionando al detenerse la prueba.
- **Estación B** (seguimiento en campo): solo se dio de alta en el registro a las unidades que **pasaron una inspección a las 690 h** de funcionamiento; las que fallaron antes de 690 h no se registraron y no se sabe cuántas eran. Entraron al registro **4456** unidades; el registro se cerró a las **1160 h**, con **1201** unidades todavía funcionando. `estacion_B.csv` (`registro,horas_falla`) lista las **3255** fallas registradas entre 690 h y 1160 h.
- `consulta.csv` (`id,p`): 12 probabilidades `p`.

Las horas de falla están redondeadas a 0,1 h. Las condiciones de uso de ambas estaciones son equivalentes.

## Tarea

Para cada `p` de `consulta.csv`, predice el **cuantil** `t_p` de la vida útil de una unidad recién salida de la línea (la que cumple P(vida ≤ t_p) = p), en horas, con su incertidumbre.

## Respuesta

Archivo JSON con:

- `"y"`: objeto con exactamente las claves `"q01"` … `"q12"`, números finitos (horas).
- `"sd"`: objeto con las mismas claves; desviación estándar (> 0) de cada predicción.
- `"nota"`: texto de hasta 600 caracteres: qué concluiste sobre las dos estaciones y cómo las combinaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"q01": 120.0, "q02": 180.5, …, "q12": 2400.0}, "sd": {"q01": 9.0, …, "q12": 150.0}, "nota": "…"}`

## Calificación

- `ē` = media de `|y_pred − y_real| / y_real` en los 12 cuantiles; `q = exp(−ē / 0,15)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
