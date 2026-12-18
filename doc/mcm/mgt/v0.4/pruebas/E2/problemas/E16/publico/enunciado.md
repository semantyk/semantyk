# Problema E16 — Corte máximo ponderado

Tienes un grafo no dirigido con **600 vértices** (numerados `0..599`) y **2397 aristas** con pesos enteros, que
pueden ser **positivos o negativos**. Está en `aristas.csv` (columnas `u,v,w`, cada arista una sola vez, `u < v`).

Un **corte** asigna cada vértice a un lado, 0 o 1. Su **valor** es la suma de los pesos `w` de las aristas cuyos
extremos quedan en lados distintos. Una arista de peso negativo que cortas resta.

## Tarea

Encuentra un corte de valor lo más alto posible.

## Respuesta

Un archivo JSON con una clave `"lado"`: una lista de exactamente 600 enteros, 0 o 1; el elemento `i` es el lado del
vértice `i`.

Ejemplo de forma (valores inventados): `{"lado": [0, 1, 1, 0, …]}` (con 600 elementos).

## Calificación

- Una respuesta es válida si tiene el formato exacto. Su valor es el del corte.
- q = (valor − v_base)/(v_ref − v_base), recortado a [0, 1], donde v_base es el valor de la heurística golosa
  constructiva (cada vértice, en orden de índice, al lado que más corta con los ya colocados) y v_ref el de una
  búsqueda larga de referencia. No se publica v_ref.
- La retroalimentación de cada envío dice si es válido y el valor de tu corte.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **mejor** envío válido.
- Ningún cálculo debería necesitar más de 3 minutos.
