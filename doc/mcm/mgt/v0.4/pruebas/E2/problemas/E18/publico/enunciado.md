# Problema E18 — Puntos lo más separados posible dentro de un polígono

`poligono.csv` da los 14 vértices (columnas `x,y`, en orden) de un polígono simple. Coloca **30 puntos** dentro del
polígono (el borde cuenta como dentro) de modo que la **distancia mínima** entre dos de ellos sea lo **mayor** posible.

## Respuesta

Un archivo JSON con una clave `"puntos"`: lista de exactamente 30 pares `[x, y]` de números finitos.

Ejemplo de forma (valores inventados): `{"puntos": [[1.25, 3.5], [2.0, 4.75], …]}` (con 30 pares).

## Calificación

- Un punto fuera del polígono (a más de 1e-9 del borde) hace **inválida** la respuesta (q = 0).
- Valor = la menor distancia euclidiana entre dos puntos distintos de la lista.
- q = (valor − v_base)/(v_ref − v_base), recortado a [0, 1], donde v_base es el valor de la heurística golosa del
  punto más lejano (cada punto nuevo, el candidato más alejado de los ya elegidos, sobre una malla fina) y v_ref el de
  una búsqueda larga de referencia. No se publica v_ref.
- La retroalimentación dice si la respuesta es válida y su valor.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **mejor** envío válido.
- Ningún cálculo debería necesitar más de 3 minutos.
