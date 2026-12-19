# Problema G03 — Una caja RC vista en el tiempo y en la frecuencia

Una caja sellada contiene una red pasiva en escalera de dos etapas, de componentes ideales:

    borne de entrada ── R1 ── nodo 1 ── R2 ── nodo 2
                                │               │
                                C1              C2
                                │               │
    borne común ────────────────┴───────────────┘

Se quieren los cuatro valores `R1`, `R2` (en kΩ) y `C1`, `C2` (en µF). Con estas unidades, R·C sale en milisegundos. Se hicieron dos mediciones de naturaleza distinta, en días diferentes:

- **Registro temporal** (`escalon.csv`, columnas `t_ms,lectura`): con la red descargada, en `t = 0` se aplicó entre los bornes una fuente de voltaje ideal de escalón, y se registró el voltaje del **nodo 2** a través de un amplificador de alta impedancia. Ni la amplitud del escalón ni la ganancia del amplificador están calibradas, así que la `lectura` está en unidades arbitrarias (proporcional al voltaje del nodo 2). Ruido aditivo del orden de 0,3 % del valor final.
- **Espectro de impedancia** (`impedancia.csv`, columnas `f_Hz,modulo_kohm`): un analizador de impedancia, conectado a los bornes con sus cables de prueba habituales, midió el **módulo** de la impedancia (en kΩ) en 18 frecuencias entre 0,5 Hz y 20 kHz. No se guardó la fase. Ruido multiplicativo del orden de 1 %.

Ajustada por separado, ninguna de las dos mediciones basta para fijar los cuatro valores.

## Tarea

Estima `R1`, `C1`, `R2` y `C2` de la red que hay dentro de la caja, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las claves `"R1"`, `"C1"`, `"R2"`, `"C2"` y números finitos como valores (kΩ y µF).
- `"sd"`: objeto con las mismas claves; cada valor es tu desviación estándar (> 0).
- `"nota"`: texto de hasta 600 caracteres: qué fija cada medición y cómo las reconciliaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"R1": 1.5, "C1": 0.9, "R2": 7.0, "C2": 3.2}, "sd": {"R1": 0.05, "C1": 0.02, "R2": 0.2, "C2": 0.1}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|valor − real| / real` en los cuatro parámetros; `q = exp(−ē / 0,2)`.
- Se calcula también el CRPS gaussiano normalizado con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
