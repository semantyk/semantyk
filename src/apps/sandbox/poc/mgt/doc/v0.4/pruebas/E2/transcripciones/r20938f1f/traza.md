1 | Leí instrucciones, método y enunciado | objetivo | Record linkage A-B con lotes de B mal documentados; asignación 1-1
2 | Inspeccioné lotes de B | dato | L2,L3 parecen MM/DD/AAAA pese a doc DD/MM
3 | Matcher v1 (fechas por lote, Hungarian) | modelo | L1,L2,L4,L5 bien; L3 mal en fecha, apellidos y municipio -> L3 tiene otra transformación
4 | Probé apellidos invertidos en L3 | supuesto | Confirmado: L3 usa MM/DD y orden materno-paterno; matches fuertes suben 601->762
5 | Revisé zona gris | dato | Errores de fecha son desplazamientos en días (±1,±2,±30,±365); apellido único en L3 = paterno. Ajusto score
6 | Zona gris tras ajuste: corte natural ~5.0 (809 pares) | medición | 4.1 con fecha -335 parece verdadero; resto <5 dudoso
7 | Hungarian sobre S recortado; envío r1 (813 pares, s>=5) | modelo | evita intercambios de pares fuertes por débiles
8 | Busqué pares perdidos entre no emparejados (fecha cercana, nombres relajados) | medición | Solo gemelos/hermanos o dudosos; tasas de emparejamiento por lote parejas (0.66-0.71): no queda otro lote mal documentado
9 | Decidí quedarme con r1 (umbral 5.0) | objetivo | Correspondencia MGT: barrera en la forma inicial (meta-modelo "B sigue la documentación"); FO-03/FI-01 por lote (L2,L3 MM/DD; L3 apellidos materno-paterno) la rompió
