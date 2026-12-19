# Problema H04 — Celdas solas y paquetes que no concuerdan

Un tipo de celda de batería de juguete se descarga a corriente constante `I` hasta un voltaje de corte; la capacidad entregada (Ah) baja cuando la caída interna de voltaje crece, y la resistencia interna de una celda depende de su temperatura. Las celdas de un mismo lote no son idénticas.

Hay dos fuentes de datos:

- `celdas.csv` (columnas `ensayo,R25_mohm,T_C,I_A,capacidad_Ah`): 48 ensayos de **celda sola** en cámara termostatizada; la celda se mantiene a la temperatura `T_C` durante toda la descarga. Antes de cada ensayo se midió la resistencia interna de esa celda a 25 °C (`R25_mohm`). Ruido de medición de la capacidad del orden de 1 %.
- `paquetes.csv` (columnas `paquete,n_celdas,refrigeracion,T_amb_C,I_A,R25_total_mohm,capacidad_Ah`): 54 ensayos de **paquetes** de `n_celdas` celdas del mismo lote conectadas **en serie**, colocadas en fila. El paquete deja de entregar carga cuando cualquiera de sus celdas llega al voltaje de corte. De cada paquete solo se midió, en reposo a 25 °C, la resistencia total de la serie (`R25_total_mohm`); no se midió cada celda. `refrigeracion` es `aire` (aire a `T_amb_C` que circula por fuera del paquete) o `liquida` (placa fría que mantiene todas las celdas a `T_amb_C`). Ruido del orden de 1 %.
- `objetivo.csv` (columnas `id,n_celdas,refrigeracion,T_amb_C,I_A,R25_total_mohm`): 12 paquetes nuevos refrigerados por aire, **más largos** y a **corrientes más altas** que los ensayados, sin capacidad medida.

Comparados de forma directa (una celda con la resistencia media del paquete a la temperatura ambiente), los paquetes y las celdas solas no dan lo mismo.

## Tarea

Predice la capacidad esperada (sin ruido de medición) de cada paquete de `objetivo.csv`, con su incertidumbre. "Esperada" se refiere al promedio sobre paquetes armados al azar con celdas del mismo lote que tengan esas mismas características medidas.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `id` de `objetivo.csv` (`"k01"`, …, `"k12"`) y números finitos (Ah).
- `"sd"`: objeto con las mismas 12 claves; desviación estándar (> 0) de cada predicción.
- `"nota"`: texto de hasta 600 caracteres con el razonamiento (opcional, no puntúa).

Ejemplo de formato (valores inventados, no informativos):

```json
{"y": {"k01": 1.11, "k02": 2.22, "...": 0.0, "k12": 3.33},
 "sd": {"k01": 0.05, "k02": 0.06, "...": 0.1, "k12": 0.07},
 "nota": "breve explicación"}
```

(Las claves `"..."` del ejemplo no son válidas: hay que poner las 12.)

## Calificación

Se califica con el error relativo medio respecto del valor verdadero (q continua entre 0 y 1; más es mejor). Se informa además el CRPS gaussiano con tus `sd`, que no entra en la calificación.

## Envío

Envía con `e4-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último**. La respuesta a cada envío solo dice si el formato es válido.
