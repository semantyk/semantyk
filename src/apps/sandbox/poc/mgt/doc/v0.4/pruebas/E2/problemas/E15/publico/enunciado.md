# Problema E15 — Dos vistas de una misma red

Hay una red no dirigida oculta (sintética) entre 392 nodos. Se tienen dos vistas de ella, obtenidas por
procedimientos distintos, y ninguna es fiel:

- `vista_1.csv`, `vista_2.csv`: aristas `u,v` observadas en cada vista.

Una de las vistas solo **pierde** aristas reales, al azar; la otra pierde menos, pero además **incluye
aristas que no existen**. No se dice cuál vista es cuál, ni las tasas, ni cómo se generaron las aristas
falsas. Los identificadores de los nodos no contienen información.

- `candidatos.csv`: 2885 pares `u,v` (cada par una vez; ninguno está en las dos vistas a la vez). Algunos
  están solo en una vista y otros en ninguna.

## Tarea

Di cuáles de los pares candidatos son aristas de la red verdadera.

## Respuesta

Un CSV (UTF-8) con encabezado `u,v` y una fila por cada par candidato que declares arista verdadera
(el orden de `u` y `v` dentro del par no importa). Los candidatos no listados se toman como "no arista".
Cada par puede aparecer una vez y debe estar en `candidatos.csv`.

Ejemplo de forma (valores inventados):

```
u,v
n012,n207
n150,n033
```

## Calificación

- F1 de tus pares declarados contra las aristas verdaderas entre los candidatos.
- F1_ref es el F1 que logra un clasificador de referencia (oculto) sobre esta misma instancia.
  q = exp(−max(0, F1_ref − F1)/0,15): igualar o superar a la referencia da q = 1.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo indica si el formato
  es válido. Cuenta el **último** envío válido.
