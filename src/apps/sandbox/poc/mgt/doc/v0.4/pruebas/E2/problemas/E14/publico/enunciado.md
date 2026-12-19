# Problema E14 — Dos estudios que se contradicen

Dos estudios observacionales (sintéticos) midieron si un tratamiento aumenta la probabilidad de
recuperación. Los participantes se describen con dos variables: `edad` (`joven`, `media`, `mayor`) y
`severidad` (`leve`, `grave`); un **subgrupo** es una combinación edad × severidad (6 subgrupos).
El efecto crudo del tratamiento (diferencia de proporciones de recuperados, tratados menos no tratados)
tiene **signo opuesto** en los dos estudios.

Supuestos que puedes dar por ciertos: dentro de cada subgrupo, recibir o no el tratamiento fue como al
azar; y la probabilidad de recuperación con y sin tratamiento de cada subgrupo es la misma en los dos
estudios y en las poblaciones objetivo. Lo que cambia entre poblaciones es la mezcla de subgrupos (y, en
los estudios, a quién se trató). El efecto del tratamiento puede variar entre subgrupos.

Archivos (`tratamiento`: 1 = tratado, 0 = no tratado):

- `estudio1_diseno.csv`, `estudio2_diseno.csv`: `edad,severidad,tratamiento,n` (cuántos participantes hay
  en cada celda; sin resultados).
- `estudio1_resultados_por_edad.csv`: `edad,tratamiento,n,recuperados` (el estudio 1 solo publicó sus
  resultados desglosados por edad).
- `estudio2_resultados_por_severidad.csv`: `severidad,tratamiento,n,recuperados` (el estudio 2 solo por
  severidad).
- `estudio1_agregado.csv`, `estudio2_agregado.csv`: `tratamiento,n,recuperados`.
- `poblaciones_objetivo.csv`: `poblacion,edad,severidad,proporcion`: la mezcla de subgrupos de 12
  poblaciones (`P01` … `P12`); las proporciones de cada población suman 1.

## Tarea

Para cada población objetivo, estima el efecto medio del tratamiento en esa población: la diferencia
entre la proporción de recuperados si todos se trataran y si nadie se tratara (en unidades de
probabilidad, por ejemplo 0,035 = 3,5 puntos porcentuales).

## Respuesta

Un JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `"P01"` … `"P12"` y el efecto estimado (número finito).
- `"sd"`: objeto con las mismas claves y la desviación estándar (> 0) de tu incertidumbre.
- `"nota"`: texto no vacío de hasta 600 caracteres: cómo reconciliaste los estudios. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"P01": 0.012, "P02": -0.040, …}, "sd": {"P01": 0.01, …}, "nota": "…"}`

## Calificación

- ē = error absoluto medio del efecto en las 12 poblaciones; q = exp(−ē/0,025).
- Se calcula además el CRPS gaussiano medio con tus `sd` (se registra, no entra en q).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo indica si el formato
  es válido. Cuenta el **último** envío válido.
