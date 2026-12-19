# Problema E05 — Dos relojes, un sistema

Un sistema emite eventos de 5 tipos (`P`, `Q`, `R`, `S`, `U`) durante unos dos días. Dos registradores independientes anotaron los eventos, cada uno con su propio reloj; los eventos **no tienen un identificador común**.

- `registro_B.csv` (`hora_B,tipo`): reloj **sincronizado con la hora oficial**; `hora_B` son segundos desde el inicio de la campaña, con error de unos pocos milisegundos. Este registrador **perdió muchos eventos**: una parte al azar y todos los de un corte de varias horas.
- `registro_A.csv` (`lectura_A,tipo`): reloj interno **sin sincronizar**: su lectura tiene un desfase desconocido y su ritmo no es exactamente el oficial (se adelanta o se atrasa de forma constante). Su resolución es de 1 ms, aunque a veces el registrador anota un evento con algo de retraso. Perdió pocos eventos.
- `zona_x.csv` (`id,tipo,lectura_A`): 50 eventos que **solo** registró A (no aparecen en `registro_B.csv` y se quitaron de `registro_A.csv`), con su tipo y su lectura en el reloj A.

## Tarea

Reconstruye la **hora oficial** (en la escala de `hora_B`: segundos desde el inicio) de los 50 eventos de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 50 claves `id` de `zona_x.csv` (`"e01"`, …, `"e50"`) y números finitos (segundos).
- `"sd"`: objeto con las mismas 50 claves; tu desviación estándar (> 0, en segundos) para cada predicción.
- `"nota"`: texto de hasta 600 caracteres: cómo relacionaste los dos relojes. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"e01": 1234.567, "e02": 98765.4, …}, "sd": {"e01": 0.05, …}, "nota": "…"}`

## Calificación

- `ē` = error absoluto medio en segundos sobre los 50 eventos; `q = exp(−ē / 4,5)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
