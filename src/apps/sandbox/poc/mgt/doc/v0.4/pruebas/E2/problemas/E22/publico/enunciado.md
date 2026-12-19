# E22 — Dos micrófonos, dos fuentes

Dos fuentes de sonido, **A** y **B**, suenan en una sala sin eco. Dos micrófonos las registran a 8000 muestras por segundo durante 4 s (`n = 0..31999`).

Cada micrófono `m` recibe cada fuente con una **ganancia** y un **retardo** propios (desconocidos, distintos para cada par fuente–micrófono; los retardos pueden ser fracciones de muestra y no pasan de unas decenas de muestras):

```
x_m(n) = a_m · A(n − τ_m) + b_m · B(n − σ_m) + ruido_m(n)
```

El ruido es pequeño. Nada más interviene (sin reverberación, sin filtros).

- `microfonos.csv` (`n,x1,x2`): las dos grabaciones.
- Se sabe que **durante los primeros 0,25 s (`n < 2000`) solo suena A**. Después, cada fuente se enciende y se apaga en tramos que no se declaran.

## Tarea

Recupera la **contribución de la fuente A a la grabación del micrófono 1**, es decir `a_1 · A(n − τ_1)`, en el intervalo `n = 16000..19999`.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 4000 claves, `"16000"`, `"16001"`, …, `"19999"`, y como valores números finitos (tu estimación de la contribución de A al micrófono 1 en cada muestra).
- `"sd"`: objeto con las mismas claves y valores > 0: tu incertidumbre (desviación estándar) de cada valor.
- `"nota"`: texto no vacío de hasta 600 caracteres con el método. No se califica.

Ejemplo de forma (valores inventados, abreviado):

```json
{"y": {"16000": 0.12, "16001": -0.31, "…": 0.0, "19999": 0.05},
 "sd": {"16000": 0.02, "16001": 0.02, "…": 0.02, "19999": 0.02},
 "nota": "…"}
```

## Calificación

- `ρ` = correlación de Pearson, **con signo y sin desplazamiento temporal**, entre tu `y` y la contribución real de A al micrófono 1 en las 4000 muestras. La escala de `y` no afecta a `ρ`, pero el signo y la alineación sí.
- **q = exp(−(1 − ρ) / 0,2)**.
- Las `sd` no entran en q; se registra además el CRPS gaussiano de tu predicción, como información.
- La retroalimentación de cada envío solo dice si el formato es válido; no informa de q.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **último** envío válido.
