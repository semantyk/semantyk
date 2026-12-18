# Problema H03 — Macetas y parcelas que no concuerdan

Un cultivo de juguete responde a la cantidad de nutriente disponible. En un mismo punto del terreno el nutriente disponible depende de dos aportes: el que ya trae el suelo (`s`, en unidades de nutriente) y el abono aplicado (`N`, en las mismas unidades por superficie). Con poco nutriente el cultivo apenas crece; con demasiado, se resiente.

Hay dos fuentes de datos que, comparadas sin más, no dan lo mismo:

- `macetas.csv` (columnas `maceta,N,s,rendimiento`): 52 macetas en invernadero con sustrato **homogéneo** de contenido de nutriente `s` conocido y dosis de abono `N` exacta, desde 0 hasta dosis de sobrefertilización. Ruido de medición del orden de 1,5 % del rendimiento.
- `parcelas.csv` (columnas `campo,N,s_media,rendimiento`): parcelas de campo en cuatro campos (`A`, `B`, `C`, `D`). En cada parcela se aplicó la dosis `N` de forma uniforme y se midió el nutriente del suelo con una muestra compuesta (`s_media`, el promedio de la parcela). El rendimiento es el **promedio de toda la parcela**. El suelo de cada campo no es uniforme dentro de las parcelas, y los campos no son iguales entre sí; no se midió nada más. Ruido de medición del orden de 1,5 %. El campo `C` solo se ensayó con dosis bajas.
- `objetivo.csv` (columnas `id,campo,N,s_media`): 12 parcelas nuevas, sin rendimiento, a dosis **más altas** que las ensayadas en su campo.

Las macetas y las parcelas usan las mismas unidades de rendimiento por superficie.

## Tarea

Predice el rendimiento medio esperado (sin ruido de medición) de cada parcela de `objetivo.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `id` de `objetivo.csv` (`"p01"`, …, `"p12"`) y números finitos.
- `"sd"`: objeto con las mismas 12 claves; desviación estándar (> 0) de cada predicción.
- `"nota"`: texto de hasta 600 caracteres con el razonamiento (opcional, no puntúa).

Ejemplo de formato (valores inventados, no informativos):

```json
{"y": {"p01": 1.23, "p02": 4.56, "...": 0.0, "p12": 7.89},
 "sd": {"p01": 0.10, "p02": 0.20, "...": 0.1, "p12": 0.30},
 "nota": "breve explicación"}
```

(Las claves `"..."` del ejemplo no son válidas: hay que poner las 12.)

## Calificación

Se califica con el error relativo medio respecto del valor verdadero (q continua entre 0 y 1; más es mejor). Se informa además el CRPS gaussiano con tus `sd`, que no entra en la calificación.

## Envío

Envía con `e4-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último**. La respuesta a cada envío solo dice si el formato es válido.
