1 | leí instrucciones, método y enunciado | objetivo | es record linkage 1-a-1 con F1; sospecha: algún lote con fecha MM/DD
2 | inspeccioné fechas por lote | dato | L2 y L3 usan MM/DD/AAAA (segundo campo >12), contrario a la doc; L1,L4,L5 DD/MM
3 | normalicé nombres/municipios (abreviaturas, mayúsculas) | modelo | listo para comparar
4 | crucé coincidencias exactas nombre+fecha por lote | dato | L3 tiene apellidos invertidos (materno paterno) en ~80%; si solo hay uno es el paterno
5 | puntuación ponderada (apellidos con ambos órdenes, nombre con iniciales, fecha con erratas/swap, municipio) sobre bloques | modelo | distribución bimodal, valle ~6.0-6.5
6 | miré pares en zona gris y diferencias de fecha en pares seguros | medición | errores de fecha típicos: ±1-2 días, ±365 días; hermanos/gemelos con nombre distinto se colaban (nombre pesaba poco)
7 | revisé zona 4-8 tras reponderar | medición | erratas cortas (toix/toxi, lua/lusa) caen como nombre distinto; orden invertido en lotes no-L3 debe penalizarse más
8 | añadí erratas por Damerau-Levenshtein con vocabulario (token raro ⇒ errata) | modelo | arregla toix/toxi; 'chllomen' es errata frecuente, uso frecuencia relativa
9 | Hungarian sobre puntuación; revisé zona baja con fecha exacta y zona 4.5-7 | medición | bajo 5.5 son hermanos/homónimos; umbral 6 (≈684 pares, ~57% de B por lote, uniforme)
10 | detecté asignación absurda (a0050 no con b0090 pese a 10.7) | otro (error de modelo) | el relleno -50 en Hungarian forzaba a asignar todas las filas; cambio a ganancia max(s-umbral,0)
11 | Hungarian corregido: 809 pares ≥6, valle claro 5.5-6 | medición | casos frontera: fechas con 2 componentes ±1 (mes y día), nombre compuesto pegado (xibecema)
12 | añadí regla de fecha por componentes y nombre compuesto sin espacios; umbral 5.5; envío 1 (814 pares) | objetivo | formato válido
13 | verificación: 87% fecha igual, 92% municipio igual en aceptados; quité 2 pares con fecha lejana y municipio distinto | medición | envío 2 (812 pares), final
