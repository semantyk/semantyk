# H10 — Topología de un alimentador de distribución

Un alimentador eléctrico de juguete es **radial** (un árbol) con raíz en la subestación `S`. Hay nueve medidores `M1`…`M9`, cada uno en un nodo distinto del árbol, con una carga propia. Puede haber **como mucho un** nodo de derivación adicional sin medidor; si existe, llámalo `H` (puede tener carga propia y varios hijos). Cada tramo une un nodo con su padre.

Durante un día se registró, minuto a minuto:

- `V_S`: tensión en la subestación (p.u.).
- `V_Mi`: tensión en el medidor i (p.u.).
- `P_Mi`: potencia consumida por la carga del medidor i (p.u.).

Cada medidor anota sus muestras con su propio reloj interno; la subestación usa la hora de referencia. Hay ruido de medición pequeño en tensiones y potencias.

## Datos

`registros.csv`, columnas `minuto,V_S,V_M1,P_M1,…,V_M9,P_M9` (1440 filas).

## Qué entregar

El padre de cada medidor (y el de `H` si lo usas). Los padres posibles son `S`, `M1`…`M9` y `H`. Debe formar un árbol con raíz `S`. Archivo JSON:

```json
{"padres": {"M1": "M4", "M2": "S", "M3": "H", "M4": "S", "M5": "M2", "M6": "M2", "M7": "H", "M8": "M7", "M9": "M1", "H": "M2"}, "nota": "texto libre opcional, hasta 600 caracteres"}
```

(Ejemplo inventado; no es informativo. Si concluyes que no hay nodo sin medidor, omite la clave `H` y no la uses como padre.)

## Calificación

q = F1 entre tus tramos (pares hijo–padre, sin dirección) y los reales. La respuesta se envía con `e4-enviar <archivo>`; tienes 8 envíos y cuenta el último. La retroalimentación solo dice si el formato es válido.
