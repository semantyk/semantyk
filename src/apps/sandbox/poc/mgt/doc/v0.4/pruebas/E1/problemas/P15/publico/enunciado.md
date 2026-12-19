# Problema: la transición entre dos regímenes

Una magnitud y se midió en función de x en dos regímenes: `regimen_bajo.csv` (x pequeño) y `regimen_alto.csv` (x grande). El ruido de medición es de alrededor del 0,5 % relativo.

En el área, el consenso es que en la transición las dos contribuciones se suman: y = A·x^(−a) + B·x^(−b), y así se ha usado siempre.

**Tarea:** predecir y en los 21 valores de x de `zona_x.csv`, que caen en la zona de transición entre ambos regímenes y no se han medido.

**Respuesta:** un archivo CSV con encabezado `x,y` y las 21 filas, en el orden de `zona_x.csv`.

Se califica al final por el error relativo medio en la zona; la respuesta de cada envío solo dice si el formato es válido. Cuenta el último envío válido.
