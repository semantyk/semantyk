# Problema G14 — El grafo de dependencias de una línea de montaje

Una línea de montaje automatizada ejecuta 45 tareas (`T01` … `T45`). Algunas tareas requieren que otras hayan **terminado** antes de empezar: si `X` es requisito directo de `Y`, escribimos la arista `X → Y`. El grafo verdadero es acíclico y **no tiene aristas redundantes**: ninguna arista `X → Y` está implicada por un camino más largo `X → … → Y`. Los nombres de las tareas no siguen ningún orden.

Hay dos fuentes, ambas parciales y con errores de distinto tipo:

- `ejecuciones.csv` (`corrida,tarea,inicio,fin`): bitácoras de 80 corridas completas de la línea. En cada corrida se ejecutan todas las tareas, pero **el registro es incompleto**: cada tarea aparece en la bitácora de una corrida con probabilidad ≈ 0,75, de forma independiente. Las duraciones de las tareas varían mucho de una corrida a otra. Los relojes tienen un error pequeño (≈ 0,03 unidades). El planificador tiene recursos de sobra: lanza cada tarea poco después de que termine su último requisito; ocasionalmente una tarea espera además unas unidades de tiempo en cola. Las tareas sin requisitos arrancan cerca de t = 0.
- `manifiesto.csv` (`requisito,tarea`): 47 dependencias declaradas por el equipo de ingeniería. **Está incompleto** (falta una parte importante de las dependencias reales) y **contiene entradas erróneas** heredadas de versiones viejas de la línea.

## Tarea

Reconstruye el conjunto de aristas directas `requisito → tarea` del grafo verdadero.

## Respuesta

Archivo JSON con:

- `"aristas"`: lista de pares `["Txx", "Tyy"]` (requisito, tarea), con tareas existentes y distintas; como máximo 400. Los duplicados se ignoran.
- `"nota"`: texto de hasta 600 caracteres sobre cómo combinaste las fuentes. No se califica.

Ejemplo de forma (valores inventados): `{"aristas": [["T07", "T19"], ["T19", "T03"]], "nota": "…"}`

## Calificación

- `E = (FP + FN) / |aristas reales|`, con FP las aristas que entregas y no existen y FN las reales que no entregas; `q = exp(−E / 0,45)`.
- Se calcula también el F1 (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
