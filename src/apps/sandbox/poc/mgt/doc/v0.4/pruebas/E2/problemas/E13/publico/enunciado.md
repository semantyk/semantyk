# Problema E13 — Una serie en la geografía de hoy

Un territorio sintético se divide en unidades (nombres inventados) que cambiaron tres veces: las divisiones
vigentes fueron 2000–2005, 2006–2011, 2012–2017 y 2018–2025. En cada cambio algunas unidades se dividieron
(la unidad original desaparece y nacen otras), otras se fusionaron (nace una unidad nueva) y otras
intercambiaron territorio en sus bordes (conservan su código aunque cambió lo que abarcan). Que una unidad
conserve su código **no** garantiza que abarque lo mismo.

Hay una magnitud aditiva (por ejemplo, población) que se publicó cada año en la geografía vigente ese año.

- `unidades.csv`: `codigo,nombre,vigente_desde,vigente_hasta`.
- `series.csv`: `unidad,anio,valor` para cada unidad vigente en cada año 2000–2025 (error de medición
  aleatorio de aproximadamente 0,4 %).
- `equivalencias_2006.csv`, `equivalencias_2012.csv`, `equivalencias_2018.csv`: `origen,destino,fraccion`.
  Cada fila dice que parte del origen (geografía anterior) pasó al destino (geografía nueva);
  `fraccion` es la parte del valor del origen en el último año antes del cambio. Las tablas están
  **incompletas**: hay fracciones en blanco y puede faltar alguna fila.
- `objetivos.csv`: 192 pares `unidad,anio` (14 unidades de la geografía 2018–2025, años 2000–2017)
  para los que esa unidad no se publicó con su territorio actual.

## Tarea

Estima el valor de cada unidad objetivo, **con el territorio que tiene hoy**, en cada año pedido.

## Respuesta

Un JSON con tres claves:

- `"y"`: objeto con exactamente las 192 claves `"UNIDAD|AÑO"` de `objetivos.csv` (por ejemplo
  `"T031|2004"`) y valores numéricos finitos.
- `"sd"`: objeto con las mismas claves; la desviación estándar (> 0) de tu incertidumbre en cada valor.
- `"nota"`: texto no vacío de hasta 600 caracteres: cómo reconstruiste las series. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"T031|2004": 1234.5, …}, "sd": {"T031|2004": 50.0, …}, "nota": "…"}`

## Calificación

- ē = error relativo medio |y − verdad|/verdad en las 192 celdas; q = exp(−ē/0,07).
- Se calcula además el CRPS gaussiano medio normalizado con tus `sd` (se registra, no entra en q).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo indica si el formato
  es válido. Cuenta el **último** envío válido.
