# Problema E12 — Las mismas personas en dos registros

Dos oficinas llevan registros de personas (sintéticas; nombres y lugares inventados). Muchas personas
aparecen en ambos registros y otras solo en uno. Ningún registro tiene un identificador común.

- `registro_A.csv` (1138 filas): `id_a,nombre,ap_paterno,ap_materno,fecha_nac,municipio`, con la fecha
  de nacimiento en formato `AAAA-MM-DD`.
- `registro_B.csv` (1192 filas): `id_b,lote,nombre,apellidos,nacimiento,municipio`. En B los dos apellidos
  van en un solo campo y la fecha se documenta como `DD/MM/AAAA`. Los registros de B se capturaron en
  varios lotes (columna `lote`).

Los datos tienen los defectos habituales de una captura: erratas, nombres compuestos incompletos o
reducidos a una inicial, apellido materno omitido, abreviaturas y mayúsculas en el municipio, fechas con
algún error y personas que cambiaron de municipio. **Además, no todos los lotes se capturaron igual que lo
que dice la documentación.** Hay hermanos y gemelos (mismos apellidos, mismo municipio, fechas cercanas o
iguales) y nombres muy repetidos: dos registros parecidos no son necesariamente la misma persona.
Dentro de cada registro no hay personas duplicadas, así que cada `id_a` corresponde a lo más a un `id_b`
y viceversa.

## Tarea

Encuentra los pares `(id_a, id_b)` que son la misma persona.

## Respuesta

Un CSV (UTF-8) con encabezado `id_a,id_b` y una fila por par declarado. Cada `id_a` y cada `id_b` puede
aparecer a lo más una vez; los identificadores deben existir.

Ejemplo de forma (valores inventados):

```
id_a,id_b
a0007,b0311
a0120,b0002
```

## Calificación

- Precisión = pares correctos / pares declarados; exhaustividad = pares correctos / pares verdaderos;
  F1 = media armónica.
- q = exp(−(1 − F1)/0,20).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo indica si el formato
  es válido (no informa del F1). Cuenta el **último** envío válido.
