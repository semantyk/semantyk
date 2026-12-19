# E25 — ¿Una ley o dos?

Dos equipos midieron una magnitud `y > 0` en función de dos variables, `x` y `z`. Los dos catálogos se archivaron como mediciones **del mismo fenómeno**, y en la zona donde se tocan sus valores empalman razonablemente. Pero cada equipo trabajó en un rango distinto de `x`:

- `conjunto_A.csv` (`x,z,y`): 60 mediciones con `x` entre 0,5 y 4 y `z` entre 10 y 30.
- `conjunto_B.csv` (`x,z,y`): 60 mediciones con `x` entre 4,5 y 10 y `z` entre 10 y 30.

Ambos tienen un error de medición aleatorio pequeño (del orden de unos pocos por ciento, relativo). Cada conjunto sale de un mecanismo determinista fijo más ese ruido.

No se sabe si los dos conjuntos obedecen **la misma ley**. Al construir esta instancia se eligió una de tres situaciones, y **cualquiera de las tres es posible**:

| declaración | significado |
| --- | --- |
| `"si"` | Una sola ley `y = f(x, z)`, con las mismas constantes, genera los dos conjuntos. |
| `"ambas"` | No hay una ley completa común, pero los dos conjuntos comparten exactamente una componente: o la manera en que `y` depende de `z` (misma forma y mismas constantes), o la manera en que depende de `x`; la otra componente difiere. |
| `"no"` | Los dos conjuntos salen de mecanismos independientes: no comparten ni la ley ni ninguna de esas componentes. |

Además puedes declarar `"ninguna"` si concluyes que los datos no permiten decidir.

## Tarea

1. Declara si existe una ley común (`ley_comun`).
2. Predice `y` (sin ruido) en los 40 puntos de `puntos_prediccion.csv` (`id,terreno,x,z`). Cada punto pertenece al **terreno** de un conjunto: los puntos con `terreno = A` se rigen por el mismo mecanismo que generó el conjunto A, y los de `terreno = B` por el que generó el B. Los puntos del terreno A tienen `x` dentro del rango de A pero `z` entre 32 y 42; los del terreno B tienen `x` entre 10 y 14 y `z` entre 5 y 35.

## Respuesta

Un archivo JSON con cuatro claves:

- `"ley_comun"`: `"si"`, `"ambas"`, `"no"` o `"ninguna"`.
- `"y"`: objeto con exactamente 40 claves, los `id` de `puntos_prediccion.csv` (`"A01"`, …, `"B20"`), y como valores números finitos.
- `"sd"`: objeto con las mismas claves y valores > 0: tu incertidumbre (desviación estándar) de cada predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: en qué te apoyaste para la declaración. No se califica.

Ejemplo de forma (valores inventados, abreviado):

```json
{"ley_comun": "ambas", "y": {"A01": 12.5, "…": 1.0, "B20": 140.0},
 "sd": {"A01": 0.5, "…": 0.1, "B20": 6.0}, "nota": "…"}
```

## Calificación

- En cada terreno `T ∈ {A, B}`: `ē_T = Σ|ŷ − y| / Σ|y|` sobre sus 20 puntos. `ē = (ē_A + ē_B) / 2`.
- Factor de declaración `m`, comparando tu declaración con la situación real de la instancia en la escala `"si"` – `"ambas"` – `"no"`: `m = 1` si coincide; `m = 0,8` si es vecina (una posición de distancia); `m = 0,6` si es la opuesta (`"si"` frente a `"no"`); `m = 0,8` si declaras `"ninguna"`.
- **q = m · exp(−ē / 0,2)**.
- Las `sd` no entran en q; se registra además el CRPS gaussiano de tu predicción, como información.
- La retroalimentación de cada envío solo dice si el formato es válido; no informa de q.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **último** envío válido.
