# Problema M08 — Dos laboratorios, dos fines

Una red de monitoreo (sintética) tomó una muestra de agua al mes en 30 sitios (`S01` a `S30`) durante 24 meses consecutivos (`mes` 1 a 24; el año 1 son los meses 1–12 y el año 2 los meses 13–24). Cada muestra se analizó para un mismo contaminante disuelto en uno de dos laboratorios; algunas muestras se dividieron y se analizaron en ambos (las dos partes tienen la misma concentración verdadera) y algunas no se analizaron. Todo análisis tiene error aleatorio.

- `lab_A.csv` (`sitio,mes,resultado_mg_L`): laboratorio A, acreditado; sus resultados se consideran sin sesgo. Reporta en mg/L. Su límite de detección es DL_A = 0.01 mg/L; por debajo de él reporta `ND`.
- `lab_B.csv` (`sitio,mes,resultado_ug_L`): laboratorio B. Reporta en µg/L y entrega solo valores numéricos (no usa códigos de no detección). Sus resultados no se han validado contra los de A.
- `alertas.csv` (`sitio,mes`): 150 muestras que hay que dictaminar.

## Tarea

1. **Alertas.** Para cada muestra de `alertas.csv`, di si su concentración verdadera supera el umbral T = 0.03 mg/L.
2. **Estadística.** Para cada sitio y año, estima la media anual verdadera: el promedio de las 12 concentraciones mensuales verdaderas del sitio en ese año (incluidos los meses sin análisis y los no detectados), en mg/L.

## Respuesta

Un archivo JSON:

```json
{"alertas": [{"sitio": "S01", "mes": 7, "alerta": true}, ...],
 "medias":  [{"sitio": "S01", "anio": 1, "media_mg_L": 0.0123}, ...]}
```

`alertas` debe tener exactamente las 150 muestras de `alertas.csv` (una vez cada una; `alerta` booleano) y `medias` exactamente 60 entradas (30 sitios × años 1 y 2; `media_mg_L` finito y no negativo).

## Calificación

- F1 de las alertas (clase positiva: concentración verdadera > T).
- Error relativo medio de las 60 medias, `|m − m_real| / m_real`.
- q = 0,5·F1 + 0,5·max(0, 1 − error relativo medio), recortada a [0, 1].
- La retroalimentación de cada envío solo indica si el formato es válido; no informa del error.
- Cuenta el **último** envío válido. Presupuesto: 12 envíos.
