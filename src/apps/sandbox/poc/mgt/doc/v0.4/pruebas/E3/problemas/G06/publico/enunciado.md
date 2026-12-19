# Problema G06 — Dos catálogos del mismo campo

Dos instrumentos fotografiaron la misma región del cielo (un campo de objetos puntuales) y cada uno produjo su catálogo. Los campos se **solapan solo en parte**, y cada catálogo tiene su propio límite de detección, de modo que muchos objetos aparecen en un catálogo y no en el otro.

- `catalogo_A.csv` (columnas `id,x_px,y_px,brillo_1,brillo_2`): posiciones en píxeles de la cámara A, en el cuadro [0, 1000] × [0, 1000], y brillo en dos bandas (magnitudes: menor = más brillante). La óptica de A introduce una **distorsión radial** simétrica alrededor del centro de su imagen, (500, 500), cuya forma no se conoce. Error de posición ≈ 0,2 px; error de brillo ≈ 0,02.
- `catalogo_B.csv` (columnas `id,u,v,brillo_B`): posiciones en el sistema propio del instrumento B, **sin distorsión**, pero con otra orientación (puede estar reflejado), otra escala y otro origen, todos desconocidos; brillo en una tercera banda, `brillo_B`, que para cada objeto depende de sus brillos en las bandas 1 y 2 de A de una forma común a todos los objetos (desconocida). Error de posición ≈ 0,2 px de A equivalentes; error de brillo ≈ 0,03.

Los `id` no tienen relación entre catálogos.

## Tarea

Encuentra los pares `(idA, idB)` que corresponden al **mismo objeto**.

## Respuesta

Un archivo JSON con dos claves:

- `"pares"`: lista de pares `[idA, idB]`, cada uno con un `id` existente de cada catálogo. Cada `id` puede aparecer **a lo sumo una vez** en toda la lista.
- `"nota"`: texto de hasta 600 caracteres: cómo encontraste la transformación entre catálogos. No se califica.

Ejemplo de forma (valores inventados): `{"pares": [["A0007", "B0412"], ["A0350", "B0019"]], "nota": "…"}`

## Calificación

- `q` = F1 de tus pares frente a los pares verdaderos (media armónica de precisión, la fracción de tus pares que son correctos, y exhaustividad, la fracción de los pares verdaderos que encontraste).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
