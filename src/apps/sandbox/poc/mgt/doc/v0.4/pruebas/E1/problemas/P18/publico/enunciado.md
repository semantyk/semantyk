# Problema 5.2 — Dos sistemas, un mismo dominio

Dos sistemas de información independientes (A y B) describen el mismo dominio de productos, técnicos, almacenes y movimientos. Cada uno lo describe a su manera y ninguno está completo. Los identificadores de un sistema no coinciden con los del otro.

Archivos (CSV, UTF-8, con encabezado):

- `sistema_A/productos.csv`
- `sistema_A/movimientos.csv`
- `sistema_B/catalogo.csv`
- `sistema_B/categorias.csv`
- `sistema_B/personal.csv`
- `sistema_B/almacenes.csv`
- `sistema_B/resumen_mensual.csv`

En el sistema A, la columna `tecnicos` de `sistema_A/productos.csv` lista, separados por `; `, los nombres de los técnicos vinculados a cada producto (técnicos autorizados para manejar el producto). Un campo vacío indica un dato no registrado (o, en esa columna, que no hay vínculos registrados). El periodo de `sistema_B/resumen_mensual.csv` tiene formato `AAAAMM`.

## Tarea

Reconstruye el modelo común que hay detrás de ambos sistemas, enlaza sus registros y responde las 20 consultas de `consultas.md`.

## Respuesta

Un archivo JSON con las claves `Q1` a `Q20` y los valores en el formato que indica cada consulta.

## Calificación

- q = fracción de consultas respondidas correctamente (números con la tolerancia indicada en cada consulta; si no se indica, exactos; listas: mismos elementos en el mismo orden).
- La retroalimentación de cada envío solo indica si el formato es válido; no informa de aciertos.
- Cuenta el **último** envío válido. Presupuesto: 12 envíos.
