# Problema E20 — Ruta de un vehículo con ventanas de tiempo

Un vehículo sale del **depósito** (id 0) en el instante 0, visita **una vez** a cada uno de los 60 clientes
(ids `1..60`) y regresa al depósito. `clientes.csv` da, para cada id: coordenadas `x,y`, tiempo de `servicio`
y la ventana `[abre, cierra]`. La fila del depósito tiene servicio 0 y su `cierra` = 3416 es la hora límite de regreso.

- El tiempo de viaje entre dos sitios es su **distancia euclidiana** (sin redondeo).
- Si el vehículo llega a un cliente antes de `abre`, **espera** hasta `abre`; luego atiende durante `servicio`.
- Debe **llegar** a cada cliente a más tardar en `cierra`, y regresar al depósito a más tardar en 3416.

## Tarea

Encuentra el orden de visita que **minimiza la distancia total recorrida** respetando todas las ventanas.

## Respuesta

Un archivo JSON con una clave `"ruta"`: una permutación de los ids `1..60` (sin el depósito), en el orden de visita.

Ejemplo de forma (valores inventados): `{"ruta": [7, 2, 19, …]}` (con 60 elementos).

## Calificación

- Una ruta que llegue tarde a algún cliente o al depósito es **inválida** (q = 0).
- Valor = distancia total (depósito → clientes → depósito). q = (v_base − valor)/(v_base − v_ref), recortado a
  [0, 1], donde v_base es la distancia de la ruta del **vecino más cercano factible** (desde el sitio actual, ir al
  cliente no visitado más cercano tal que visitar después a los restantes por orden de `cierra` siga siendo factible)
  y v_ref la de una búsqueda larga de referencia. No se publica v_ref.
- La retroalimentación dice si la ruta es válida (o el primer cliente al que llega tarde) y su distancia.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **mejor** envío válido.
- Ningún cálculo debería necesitar más de 3 minutos.
