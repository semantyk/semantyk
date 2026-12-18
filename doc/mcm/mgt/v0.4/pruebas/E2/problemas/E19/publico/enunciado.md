# Problema E19 — Colorear un grafo geométrico con pares que deben diferir

`puntos.csv` da 250 vértices (numerados `0..249`) como puntos del cuadrado unitario. Dos vértices son **vecinos**
si su distancia es ≤ 0.195441; la lista explícita de los 3004 pares vecinos está en `aristas.csv` (manda esta lista).
Además, `distintos.csv` da 6000 pares de vértices **no vecinos** que también deben llevar colores distintos.

## Tarea

Asigna a cada vértice un color (un entero ≥ 0) de modo que los extremos de cada par de `aristas.csv` y de cada par de
`distintos.csv` tengan colores distintos, usando el **menor número de colores** posible.

## Respuesta

Un archivo JSON con una clave `"color"`: lista de exactamente 250 enteros entre 0 y 249; el elemento `i` es el color
del vértice `i`.

Ejemplo de forma (valores inventados): `{"color": [0, 3, 1, 0, …]}` (con 250 elementos).

## Calificación

- Una respuesta con algún par en conflicto (mismo color) es **inválida** (q = 0).
- Valor = número de colores distintos usados. q = (v_base − valor)/(v_base − v_ref), recortado a [0, 1], donde
  v_base es el valor del primer ajuste (cada vértice, en orden de índice, toma el menor color que no use ninguno de
  sus vecinos ni de sus pares obligados ya coloreados) y v_ref el de una búsqueda larga de referencia. No se publica v_ref.
- La retroalimentación dice si la respuesta es válida (o cuántos conflictos tiene) y su número de colores.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **mejor** envío válido.
- Ningún cálculo debería necesitar más de 3 minutos.
