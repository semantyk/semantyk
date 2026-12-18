# E21 — Una imagen vista solo por sus sumas

Hay una imagen binaria oculta de **28 × 28** píxeles. El píxel `(i, j)` está en la fila `i` (0 arriba) y la columna `j` (0 a la izquierda); vale 1 (encendido) o 0.

Solo conoces sus sumas exactas (sin ruido) en tres direcciones:

- `filas.csv` (`i,suma`): número de píxeles encendidos en cada fila `i = 0..27`.
- `columnas.csv` (`j,suma`): número de píxeles encendidos en cada columna `j = 0..27`.
- `diagonales.csv` (`k,suma`): número de píxeles encendidos con `i − j = k`, para `k = −27..27`.

## Regla de forma (se cumple en la imagen oculta)

- Los píxeles encendidos forman **exactamente 4 objetos**.
- Cada objeto es **convexo en el sentido digital**: es exactamente el conjunto de píxeles cuyo centro `(i + 0,5, j + 0,5)` cae dentro de cierto polígono convexo. Además cada objeto es conexo por lados (4-conexo) y tiene al menos 12 píxeles.
- Los objetos **no se tocan**: ningún píxel de un objeto es vecino (por lado ni por esquina) de un píxel de otro objeto.

Muchas imágenes binarias distintas tienen las mismas tres proyecciones; la regla de forma es lo que permite decidir entre ellas.

## Tarea

Reconstruye la imagen oculta.

## Respuesta

Un archivo JSON con dos claves:

- `"imagen"`: lista de 28 cadenas, una por fila (de `i = 0` a `i = 27`), cada una de 28 caracteres `'0'` o `'1'` (de `j = 0` a `j = 27`).
- `"nota"`: texto no vacío de hasta 600 caracteres con el método que usaste. No se califica.

Ejemplo de forma (valores inventados, abreviado):

```json
{"imagen": ["0000000000000000000000000000", "0001100000000000000000000000", "…26 filas más…"], "nota": "…"}
```

## Calificación

- `e` = (número de píxeles en que tu imagen difiere de la oculta) / (número de píxeles encendidos de la imagen oculta).
- **q = exp(−e / 0,5)**. Una imagen idéntica da q = 1; una imagen vacía da q ≈ 0,14.
- La retroalimentación de cada envío solo dice si el formato es válido; no informa de q.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **último** envío válido.
