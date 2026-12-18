# Problema H02 — Intercambiadores sucios: banco de pruebas frente a operación

Una flota de 14 intercambiadores de calor de haz de tubos trabaja en las mismas condiciones de temperatura de entrada. Cada intercambiador tiene muchos tubos en paralelo, y **los tubos no se ensucian por igual**: dentro de un mismo equipo, unos tubos tienen mucho depósito y otros casi nada. La potencia térmica que transfiere un tubo depende de la velocidad del fluido en ese tubo y de su resistencia de ensuciamiento `R`; la forma exacta de esa dependencia no se conoce.

## Datos

- `banco.csv` (columnas `R_ensuciamiento,velocidad,potencia`): 49 mediciones en un banco de pruebas con **un solo tubo**, de ensuciamiento `R` conocido (7 valores, de 0 a 1,8) y velocidad impuesta (7 valores, de 0,5 a 3,6). Ruido multiplicativo de alrededor de 1,5 %.
- `equipos.csv` (columnas `equipo,R_medio_estimado,frac_casi_limpios`): para cada equipo, la resistencia de ensuciamiento **media** de sus tubos (estimada, con error de alrededor de 3 %) y, de una boroscopía rápida de 150 tubos elegidos al azar, la fracción de tubos cuya `R` es menor que una cuarta parte de la media del equipo.
- `inspeccion.csv` (columnas `equipo,tubo,R_ensuciamiento`): en dos equipos (E03 y E09) se midió la `R` de 40 tubos al azar (error de alrededor de 5 %).
- `operacion.csv` (columnas `equipo,velocidad_media,potencia_por_tubo`): registros de operación de cada equipo a 4 velocidades medias (de 0,7 a 1,6): potencia total dividida entre el número de tubos. Ruido multiplicativo de alrededor de 1 %. En operación el caudal **no se reparte por igual** entre los tubos: los tubos más sucios reciben menos caudal (la forma de esa relación no se conoce); `velocidad_media` es el promedio sobre todos los tubos.
- `objetivo.csv` (columnas `id,equipo,velocidad_media`): 28 condiciones futuras.

## Escenario a predecir

En cada equipo se limpiará el **30 % de los tubos más sucios** de ese equipo (su `R` pasa a 0); el resto no se toca. Después, cada equipo operará a las velocidades medias 2,4 y 3,2 (el caudal se seguirá repartiendo entre tubos según su ensuciamiento, como en operación).

## Tarea

Predice la `potencia_por_tubo` (sin ruido) de cada equipo, después de la limpieza, en las 28 condiciones de `objetivo.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 28 claves `id` de `objetivo.csv` (`"z01"`, …, `"z28"`) y números finitos.
- `"sd"`: objeto con las mismas 28 claves; cada valor es tu desviación estándar (> 0).
- `"nota"`: texto de hasta 600 caracteres sobre cómo reconciliaste banco y operación. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"z01": 1.3, "z02": 1.7, …, "z28": 1.1}, "sd": {"z01": 0.05, …, "z28": 0.04}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en las 28 condiciones; `q = exp(−ē / 0,07)`.
- Se calcula también el CRPS gaussiano normalizado con tus `sd` (para análisis; no entra en `q`).
- Envía con `e4-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
