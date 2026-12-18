# Consultas del problema 5.2

Responde las 20 consultas en un único archivo JSON con la forma `{"Q1": ..., "Q2": ..., ..., "Q20": ...}` (las 20 claves son obligatorias).

- Número entero o número: un valor JSON numérico (sin unidades ni texto).
- Lista: un arreglo JSON en el orden indicado (`[]` si no hay elementos).
- Cadena o entero identificador: un valor JSON del tipo indicado.
- Salvo que se indique tolerancia, la respuesta debe ser exacta.
- "Persona" se refiere a las personas del archivo `sistema_B/personal.csv`, identificadas por `id_persona`.

## Q1

¿Cuántos productos distintos existen en total, considerando ambos sistemas (un mismo producto registrado en los dos sistemas cuenta una sola vez)?

Formato: número entero.

## Q2

¿Cuántos productos están registrados en ambos sistemas?

Formato: número entero.

## Q3

Lista de los `id_producto` del sistema B cuyos productos no están registrados en el sistema A.

Formato: lista de enteros en orden ascendente.

## Q4

Lista de los `codigo` del sistema A cuyos productos no están registrados en el sistema B.

Formato: lista de cadenas en orden ascendente (orden lexicográfico).

## Q5

Suma del peso, en kg, de todos los productos (de cualquiera de los dos sistemas) de la categoría con `cod_cat` = `C63`.

Formato: número (en kg); tolerancia relativa 1e-6.

## Q6

Total de unidades de todos los movimientos del periodo 2031-06 ocurridos en almacenes de la región `Oriente`. Cada movimiento real cuenta una sola vez.

Formato: número entero.

## Q7

¿Cuál es el `id_persona` del responsable del almacén con el mayor total de unidades en todo el periodo (todos los movimientos, cada uno contado una vez)?

Formato: entero.

## Q8

Lista de los `codigo` del sistema A de los productos que tienen registrado (en la columna `tecnicos` del sistema A) a la persona responsable del almacén con `id_almacen` = 68.

Formato: lista de cadenas en orden ascendente.

## Q9

¿Cuántas personas son responsables de al menos un almacén y además figuran en la columna `tecnicos` de al menos un producto del sistema A?

Formato: número entero.

## Q10

Lista de los `id_persona` de las personas con ciudad `Valle Garza` que figuran en la columna `tecnicos` de al menos un producto de la categoría con `cod_cat` = `C63`.

Formato: lista de enteros en orden ascendente.

## Q11

Promedio del peso, en g, de los productos que tienen registrada en la columna `tecnicos` del sistema A a la persona con `id_persona` = 72. Usa el dato de peso de cualquiera de los dos sistemas.

Formato: número (en g); tolerancia relativa 1e-6.

## Q12

Total de unidades de todos los movimientos (cada uno contado una vez) ocurridos en almacenes cuyo responsable tiene ciudad `Monte Tejón`.

Formato: número entero.

## Q13

Entre los productos registrados en el sistema A, ¿cuál tiene el mayor total de unidades en almacenes de la región `Norte`? Responde su `codigo` del sistema A.

Formato: cadena.

## Q14

Cuenta los pares (producto del sistema A, persona) tales que la persona figura en la columna `tecnicos` de ese producto y además es responsable de algún almacén donde ese producto tuvo al menos un movimiento.

Formato: número entero.

## Q15

Lista de los `id_almacen` de los almacenes donde hubo al menos un movimiento de algún producto que tiene registrada en la columna `tecnicos` del sistema A a la persona con `id_persona` = 26.

Formato: lista de enteros en orden ascendente.

## Q16

Suma del peso, en g, de los productos registrados en el sistema A que no tienen a ninguna persona en la columna `tecnicos`.

Formato: número (en g); tolerancia relativa 1e-6.

## Q17

¿En qué periodo mensual hubo el mayor total de unidades en almacenes de la región `Poniente` (cada movimiento contado una vez)?

Formato: cadena con formato `AAAA-MM`.

## Q18

Número de movimientos (cada uno contado una vez) de productos de la categoría con `cod_cat` = `C70` ocurridos en almacenes con capacidad mayor que 2000.

Formato: número entero.

## Q19

¿En qué almacén ocurrió el movimiento con `folio` = `F31821` del sistema A? Responde su `id_almacen` del sistema B.

Formato: entero.

## Q20

¿Cuántos productos distintos (de cualquiera de los dos sistemas) tienen peso mayor que 10.927 kg y tuvieron al menos un movimiento en un almacén de la región `Oriente`?

Formato: número entero.
