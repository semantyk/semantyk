# Problema H12 — Dos almacenes, dos mezclas de pedidos, registros incompletos

Dos almacenes, **A** y **B**, usan el mismo proceso de preparación y transporte, pero reciben pedidos de tamaño muy distinto. El tamaño de un pedido es su número de **líneas** (1 a 20). Del proceso se sabe:

- El tiempo de entrega (horas) de un pedido depende solo de su número de líneas, más una variabilidad aleatoria **multiplicativa** (aproximadamente lognormal, de la misma dispersión para todos los tamaños). La parte de preparación crece de forma suave y cóncava con el número de líneas, aproximadamente como una potencia.
- Los pedidos de **más de 8 líneas** no caben en una caja estándar y pasan por un andén de consolidación, que **suma un retraso fijo** (desconocido) a la parte de preparación antes de la variabilidad multiplicativa.
- Todo esto es igual en los dos almacenes.

Los pedidos llegan por tres canales (`web`, `telefono`, `edi`). El sistema de registro de cada canal **pierde algunos pedidos, sobre todo los que tardan más**: la probabilidad de que un pedido no quede registrado depende de su tiempo de entrega y del canal, de forma desconocida, y es igual en los dos almacenes. Los almacenes reciben proporciones distintas de cada canal.

No se conoce el número de líneas de ningún pedido individual; solo la distribución de tamaños de cada almacén.

## Datos

- `registros.csv` (`almacen, canal, horas_entrega`): los pedidos que sí quedaron registrados.
- `facturacion.csv` (`almacen, canal, pedidos_facturados`): número **real** de pedidos de cada almacén y canal en el mismo periodo (la facturación no pierde pedidos, pero no guarda tiempos).
- `mezcla_A.csv`, `mezcla_B.csv` (`lineas, fraccion`): distribución del número de líneas por pedido en cada almacén.
- `auditoria_B.csv` (`almacen, canal, horas_entrega`): 50 pedidos del almacén B elegidos al azar y seguidos a mano de principio a fin (sin pérdidas).
- `escenarios_mezcla.csv` (`lineas, E1, …, E5`): cinco mezclas de tamaños nuevas (fracción de pedidos con cada número de líneas) que se están evaluando para reorganizar la operación.
- `consultas.csv` (`id, escenario, magnitud`): 10 consultas.

## Tarea

Para cada escenario, suponiendo el mismo proceso y una operación grande con esa mezcla de tamaños, predice el **tiempo de entrega verdadero** (de todos los pedidos, registrados o no): su **media** (`magnitud = media`) y su **percentil 90** (`magnitud = p90`), en horas, con su incertidumbre.

## Respuesta

Un archivo JSON con:

- `"y"`: objeto con exactamente las claves `Q01` … `Q10` y la predicción en horas (número positivo).
- `"sd"`: objeto con las mismas claves y la desviación estándar (> 0) de cada predicción, en horas.
- `"nota"`: texto opcional de hasta 600 caracteres con tu razonamiento.

Ejemplo de formato (valores inventados):

```json
{"y": {"Q01": 10.0, "Q02": 20.0, "...": 10.0, "Q10": 20.0},
 "sd": {"Q01": 1.0, "Q02": 2.0, "...": 1.0, "Q10": 2.0},
 "nota": "..."}
```

(en el archivo real deben estar las 10 claves, sin `"..."`).

Se califica el error relativo medio (q = exp(−error/escala), sin piso). Envía la respuesta con `e4-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último**. La retroalimentación solo dice si el formato es válido.
