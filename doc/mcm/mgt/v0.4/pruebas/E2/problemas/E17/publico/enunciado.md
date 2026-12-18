# Problema E17 — Programar un proyecto con recursos limitados

Un proyecto tiene **80 tareas** (numeradas `0..79`) y **4 recursos renovables**.

- `tareas.csv`: columnas `tarea, duracion, r1..r4, predecesoras`. `duracion` es entera (unidades de tiempo);
  `rk` es cuántas unidades del recurso k usa la tarea **durante todo** el tiempo que se ejecuta; `predecesoras` es
  la lista, separada por `;`, de las tareas que deben **terminar** antes de que esta empiece (vacía si no hay).
- `recursos.csv`: capacidad de cada recurso (unidades disponibles en cada instante).

Una tarea que empieza en `s` ocupa el intervalo `[s, s + duracion)`. No se puede interrumpir.

## Tarea

Asigna a cada tarea un instante de inicio entero `s ≥ 0` de modo que:

1. cada tarea empieza cuando ya terminaron todas sus predecesoras (`s_j ≥ s_i + duracion_i`);
2. en cada instante `t`, la suma de `rk` de las tareas en ejecución no excede la capacidad de cada recurso;

y la **duración total** (el mayor `s + duracion`) sea lo **menor** posible.

## Respuesta

Un archivo JSON con una clave `"inicio"`: lista de exactamente 80 enteros; el elemento `j` es el inicio de la tarea `j`.

Ejemplo de forma (valores inventados): `{"inicio": [0, 4, 4, 9, …]}` (con 80 elementos).

## Calificación

- Una respuesta que viole una precedencia o una capacidad es **inválida** (q = 0).
- Valor = duración total. q = (v_base − valor)/(v_base − v_ref), recortado a [0, 1], donde v_base es la duración
  del esquema serial que programa, en cada paso, la tarea disponible de menor índice lo antes posible, y v_ref la de
  una búsqueda larga de referencia. No se publica v_ref.
- La retroalimentación dice si la respuesta es válida (o qué falla) y su duración total.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **mejor** envío válido.
- Ningún cálculo debería necesitar más de 3 minutos.
