# Problema: dos regímenes de una misma magnitud

Dos equipos midieron la magnitud y en función de x, cada uno en un rango distinto: `regimen_A.csv` (x de 0,2 a 5) y `regimen_B.csv` (x de 4 a 12). El ruido de medición de ambos es de unas 0,02 unidades. Se espera que ambas series describan un mismo sistema.

**Tarea:** decide si existe una forma C que describa las dos series y prediga y en la zona `zona_x.csv` (x de 5,5 a 8,5).

**Respuesta:** un archivo JSON con:

- `"veredicto"`: `"C"` si existe una forma común, o `"sin_C"` si los datos muestran que no puede existir.
- `"justificacion"`: texto breve.
- `"prediccion"`: si el veredicto es `"C"`, lista de 13 números (y para cada x de `zona_x.csv`, en orden); si es `"sin_C"`, puede omitirse.

Se califica al final con la clave oculta; la respuesta de cada envío solo dice si el formato es válido. Cuenta el último envío válido.
