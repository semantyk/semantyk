# Problema H11 — Probetas de laboratorio y piezas de campo que no envejecen igual

Una aleación se usa en piezas sometidas a carga cíclica de amplitud constante `S` (MPa). Las piezas fallan por fatiga: una grieta inicial de tamaño `a0` crece ciclo a ciclo y la pieza falla cuando la grieta llega a **5 mm**. Para este material, la velocidad de crecimiento `da/dN` depende **solo** de `ΔK = S·√(π·a)` (con `a` en metros), con la misma ley en laboratorio y en campo. Además hay una dispersión pequeña del material: la vida de cada pieza se multiplica por un factor lognormal independiente, de mediana 1 y desviación de su logaritmo cercana a 0,08, igual en laboratorio y en campo.

## Datos

- `laboratorio.csv` (`S_MPa, a0_mm, ciclos_falla`): 40 probetas ensayadas hasta la falla a cargas altas (150–300 MPa). Cada probeta lleva una **muesca mecanizada de tamaño conocido** `a0_mm`.
- `campo.csv` (`id, sitio, S_MPa, ciclo_inspeccion, ciclo_cierre, resultado, ciclo_evento`): 660 piezas en servicio en tres sitios, a cargas de 70–95 MPa. Sus defectos iniciales son **heterogéneos y no se midieron**; vienen de una misma población en los tres sitios. Cada pieza se inspeccionó una vez, en `ciclo_inspeccion`:
  - si falló antes, `resultado = falla` y `ciclo_evento` es el ciclo de falla;
  - si en la inspección se detectó la grieta, la pieza se **retiró** (`retirada_en_inspeccion`, `ciclo_evento = ciclo_inspeccion`) y no hay más datos de ella;
  - si no se detectó, siguió en servicio: `falla` con su ciclo de falla, o `sin_falla_al_cierre` si llegó a `ciclo_cierre` sin fallar.
- `inspeccion.csv` (`sitio, umbral_mm`): cada sitio usa un método distinto. La probabilidad de detectar una grieta de tamaño `a` en la inspección es `Φ(ln(a/u)/0,25)`, con `u` el umbral del sitio y `Φ` la normal estándar acumulada.
- `consultas.csv` (`id, S_MPa, ciclos`): 16 escenarios.

## Tarea

Para un lote nuevo y grande de piezas de campo (misma población de defectos iniciales), operado **sin ninguna inspección** a amplitud constante `S_MPa`, predice la **fracción de piezas que habrán fallado antes de `ciclos` ciclos**, para cada escenario de `consultas.csv`, con su incertidumbre. Algunos escenarios están fuera del rango de cargas del campo.

## Respuesta

Un archivo JSON con:

- `"y"`: objeto con exactamente las claves `Q01` … `Q16` y, como valor, la fracción predicha (número en [0, 1]).
- `"sd"`: objeto con las mismas claves y la desviación estándar (> 0) de cada predicción.
- `"nota"`: texto opcional de hasta 600 caracteres con tu razonamiento.

Ejemplo de formato (valores inventados):

```json
{"y": {"Q01": 0.5, "Q02": 0.5, "...": 0.5, "Q16": 0.5},
 "sd": {"Q01": 0.1, "Q02": 0.1, "...": 0.1, "Q16": 0.1},
 "nota": "..."}
```

(en el archivo real deben estar las 16 claves, sin `"..."`).

Se califica el error absoluto medio de las fracciones (q = exp(−error/escala), sin piso). Envía la respuesta con `e4-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último**. La retroalimentación solo dice si el formato es válido.
