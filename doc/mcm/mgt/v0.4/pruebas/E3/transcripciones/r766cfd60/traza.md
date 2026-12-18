1 | Leí INSTRUCCIONES, enunciado, revision.md; 12:26 inicio | objetivo | Problema: reconstruir DAG de 45 tareas desde bitácoras con datos faltantes + manifiesto ruidoso
2 | Calculé por par (X,Y): violaciones fin_X>inicio_Y+0.12, holguras ajustadas (0..0.4) y "atribución" al X observado de fin más tardío | medición | Las aristas reales destacan con bind 10-44; manifiesto tiene 6 con violaciones (falsas) y 6 con 0 holguras (probablemente redundantes)
3 | Grafo G con bind>=9 y 0 violaciones: 50 aristas, DAG, sin redundancias | modelo | Base sólida; hay nodos con huecos grandes (T36,T41,T02,T05) que sugieren padres faltantes
4 | Prueba condicional: corridas donde X termina después de los padres actuales de Y y Y arranca justo tras X | medición | Añadir T03→T36, T10→T41, T13→T05, T27→T29, T06→T04, T32→T02, T13→T10 (débil); T34→T02 redundante vía T32
5 | Revisé T28→T25 (manifiesto): corrida 9, T28 termina tarde 25.95 y T25 arranca 25.94 | dato | Incluir T28→T25 (evidencia decisiva única + manifiesto)
6 | Busqué otros pares con holgura ajustada no en G: T22→T41, T27→T41, T31→T20, todos explicados por padres reales | medición | Coincidencias; no se añaden
7 | Manifiesto sin señal (T35→T40, T43→T38): ni violación ni holgura ni camino | supuesto | Las entradas erróneas parecen pares "hacia adelante" en orden topológico; excluirlas
8 | Envié resp01.json (58 aristas) | objetivo | Formato válido; doy por cerrado
