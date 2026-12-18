# Problema G12 — La ley de fuerza vista por dos cámaras

Un disco pequeño se desliza sin fricción sobre una mesa horizontal y es atraído hacia un punto fijo de la mesa (el centro) por una fuerza **central**: por unidad de masa, la aceleración apunta siempre al centro y su módulo `a(r)` depende solo de la distancia `r` al centro. No hay otras fuerzas. No se conoce la forma de `a(r)`.

Se lanzó el disco varias veces y se grabaron sus posiciones desde arriba con dos cámaras:

- `camara_A.csv`: 3 órbitas grabadas por la cámara A, fija al edificio, con el disco a distancias entre ~1,0 y ~2,2 m del centro.
- `camara_B.csv`: 3 órbitas grabadas por la cámara B, con el disco entre ~2,6 y ~4,2 m del centro. La cámara B estaba en otro soporte del montaje; no consta si ese soporte permaneció quieto durante las grabaciones.

Columnas de ambos: `orbita,t_s,x_m,y_m` (tiempo en segundos desde el inicio de esa órbita; posición en metros). Cada cámara da coordenadas en su propio sistema de ejes, **con el origen en el centro de atracción** y escala correcta en metros. El ruido de cada posición es de unos 0,2 mm, independiente entre fotogramas.

- `consultas.csv` (columnas `id,r_m`): 12 distancias, seis por debajo de 1 m y seis por encima de 4,5 m, donde no hay datos.

## Tarea

Predice el módulo de la aceleración central `a(r)` (m/s², la que mediría un observador en reposo respecto al edificio) en cada una de las 12 distancias de `consultas.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 12 claves `id` (`"q01"`, …, `"q12"`) y números finitos (m/s²).
- `"sd"`: objeto con las mismas 12 claves; cada valor es tu desviación estándar (> 0), en m/s².
- `"nota"`: texto de hasta 600 caracteres: qué concluiste de cada cámara y cómo las reconciliaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"q01": 2.1, "q02": 1.7, …, "q12": 0.004}, "sd": {"q01": 0.2, …, "q12": 0.001}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en las 12 distancias; `q = exp(−ē / 0,16)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
