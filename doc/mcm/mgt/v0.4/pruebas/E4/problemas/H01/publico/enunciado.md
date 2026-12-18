# Problema H01 — El catalizador de planta no rinde lo que dice el laboratorio

Un catalizador sólido poroso se usa en forma de partículas. La velocidad de reacción por unidad de masa de catalizador, `r`, depende de la temperatura `T` (en K) y del tamaño de partícula `d` (en µm): las partículas grandes aprovechan peor su interior. La forma exacta de esa dependencia no se conoce.

## Datos

- `laboratorio.csv` (columnas `tamiz_um,T_K,velocidad`): 49 mediciones en un microrreactor ideal con partículas **tamizadas** (todas prácticamente del mismo tamaño `d = tamiz_um`), a 7 tamaños y 7 temperaturas entre 480 y 600 K. Ruido multiplicativo de alrededor de 2 %.
- `lotes.csv` (columnas `lote,d50_masa_um,finos_menor100um`): 16 lotes de catalizador **sin tamizar** que se cargan en el reactor de planta. Cada lote tiene su propia distribución de tamaños, que no se midió completa: el proveedor solo informa la mediana en masa `d50_masa_um` (con error de alrededor de 2 %) y la fracción en masa de partículas menores de 100 µm (`finos_menor100um`, con error absoluto de alrededor de 0,008).
- `planta.csv` (columnas `lote,T_K,velocidad`): velocidad por unidad de masa medida en el reactor de planta para cada lote a 490, 510 y 530 K. Ruido multiplicativo de alrededor de 2 %. El reactor de planta no tiene las condiciones de flujo del microrreactor.
- `objetivo.csv` (columnas `id,lote,T_K`): 32 condiciones (cada lote a 570 y a 600 K) sin medir.

El proveedor sugiere predecir la planta con la curva de laboratorio evaluada en `d50_masa_um`. En planta, esa sugerencia no concuerda con lo medido.

## Tarea

Predice la velocidad que se medirá **en el reactor de planta** (sin ruido) en cada una de las 32 condiciones de `objetivo.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 32 claves `id` de `objetivo.csv` (`"z01"`, …, `"z32"`) y números finitos.
- `"sd"`: objeto con las mismas 32 claves; cada valor es tu desviación estándar (> 0).
- `"nota"`: texto de hasta 600 caracteres sobre cómo reconciliaste laboratorio y planta. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"z01": 4.2, "z02": 6.9, …, "z32": 5.1}, "sd": {"z01": 0.2, …, "z32": 0.3}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en las 32 condiciones; `q = exp(−ē / 0,22)`.
- Se calcula también el CRPS gaussiano normalizado con tus `sd` (para análisis; no entra en `q`).
- Envía con `e4-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
