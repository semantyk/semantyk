# H09 — Red de reacciones a partir de dos laboratorios

Un sistema de juguete de seis especies químicas medidas (A, B, C, D, E, F) evoluciona en un reactor cerrado, isotermo y bien mezclado. Todas las reacciones son conversiones de primer orden de una especie en otra (`X -> Y`, con tasa proporcional a la concentración de X). Puede existir **como mucho una** especie intermedia adicional que ningún laboratorio mide; si existe, llámala `Z`.

Dos laboratorios corrieron el mismo sistema con condiciones iniciales distintas, preparadas en el instante en que se mezclan los reactivos:

| Laboratorio | Mezcla inicial preparada | Muestreo reportado |
| --- | --- | --- |
| L1 | A = 1,0; C = 0,6; resto 0 | cada 0,25 desde t = 0 hasta t = 6 |
| L2 | B = 1,0; D = 0,7; resto 0 | cada 2,0 desde t = 0 hasta t = 16 |

El tiempo `t` del archivo es el que cada laboratorio anotó en su bitácora. Las concentraciones tienen ruido de medición (relativo y absoluto, pequeño).

## Datos

`concentraciones.csv`, columnas `lab,t,A,B,C,D,E,F`.

## Qué entregar

La lista completa de reacciones directas (aristas dirigidas) de la red, incluidas las que entran o salen de `Z` si concluyes que existe. Solo nodos `A`–`F` y `Z`; sin autoaristas. Archivo JSON:

```json
{"aristas": ["F->A", "C->Z", "Z->B"], "nota": "texto libre opcional, hasta 600 caracteres"}
```

(Ejemplo inventado; no es informativo.)

## Calificación

q = F1 entre tus aristas y las reales (precisión y exhaustividad cuentan por igual). La respuesta se envía con `e4-enviar <archivo>`; tienes 8 envíos y cuenta el último. La retroalimentación solo dice si el formato es válido.
