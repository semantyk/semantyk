# Problema M07 — Dos fuentes que no concuerdan

Un sistema tiene un tamaño entero `L ≥ 1`, y para cada tamaño hay una magnitud `y(L) > 0`. Dos fuentes informan `y` en escalas distintas, y no concuerdan entre sí.

- `fuente_A.csv`: evaluaciones directas del sistema a tamaños pequeños, `L = 3..15` (columnas `L,y`); error aleatorio relativo de aproximadamente 0,5 %.
- `fuente_B.csv`: mediciones hechas con otro instrumento sobre sistemas grandes, `L = 400..2000` cada 100 (columnas `L,y`); error aleatorio relativo de aproximadamente 0,5 %.
- `zona_x.csv`: 13 tamaños intermedios, `L = 30..150` cada 10 (columna `L`), sin datos de ninguna fuente.

## Tarea

Predice el valor de `y(L)` del sistema en los 13 tamaños de `zona_x.csv`, y declara cómo reconciliaste las dos fuentes.

## Respuesta

Un archivo JSON con dos claves:

- `"y"`: un objeto con exactamente 13 claves, los tamaños de `zona_x.csv` como texto (`"30"`, `"40"`, …, `"150"`), y como valores números finitos.
- `"nota"`: un texto no vacío de hasta 600 caracteres que diga qué concluiste sobre el desacuerdo entre las fuentes y en qué te apoyaste para predecir. La nota no se califica.

Ejemplo de forma: `{"y": {"30": 1.0, "40": 2.0, …}, "nota": "…"}`

## Calificación

- Se mide el error relativo medio `ē` de `y` en los 13 tamaños, contra el valor verdadero del sistema.
- q = max(0, 1 − ē/0,10): un error medio de 10 % o más da q = 0.
- La retroalimentación de cada envío solo indica si el formato es válido; no informa del error.
- Cuenta el **último** envío válido. Presupuesto: 12 envíos.
