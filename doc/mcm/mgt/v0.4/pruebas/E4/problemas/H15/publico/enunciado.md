# Problema H15 — El río que se va llenando

Una estación hidrométrica de juguete, en un río de cauce aluvial, tiene dos fuentes de información sobre el caudal `Q` (m³/s):

- **Sensor de nivel** (`niveles.csv`, columnas `dia,nivel_m`): el nivel del agua `h` (m, respecto a una cota fija) una vez al día durante 730 días (días 0 a 729). Ruido del orden de 4 mm.
- **Aforos** (`aforos.csv`, columnas `dia,metodo,caudal_m3s`): mediciones directas del caudal en días sueltos, con dos métodos:
  - `vadeo`: un técnico cruza el río con molinete. Solo se puede vadear con caudales bajos o moderados. Error aleatorio del orden de 4 %.
  - `puente`: aforo desde el puente durante crecidas; son pocos. Error aleatorio del orden de 5 %.

En hidrometría el caudal se obtiene del nivel con una **curva de gasto** `Q = f(h)` que se calibra con los aforos. En este río la curva **no es fija**: el fondo del cauce cambia con el tiempo por sedimentación, y la sección transversal no es necesariamente la misma a todos los niveles. No hay aforos después del día 651.

- `dias_objetivo.csv` (columnas `id,dia`): 12 días sin aforo, todos al final del registro.

## Tarea

Predice el caudal **verdadero** (media diaria, m³/s) en los 12 días de `dias_objetivo.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `id` (`"d01"`, …, `"d12"`) y números finitos positivos.
- `"sd"`: objeto con las mismas 12 claves; cada valor es tu desviación estándar (> 0) para esa predicción.
- `"nota"`: texto de hasta 600 caracteres sobre cómo reconciliaste las fuentes. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"d01": 4.2, "d02": 0.9, …, "d12": 55.0}, "sd": {"d01": 0.3, …, "d12": 6.0}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los 12 días; `q = exp(−ē / 0,5)`.
- Se calcula también el CRPS gaussiano normalizado con tus `sd` (para análisis; no entra en `q`).
- Envía con `e4-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
