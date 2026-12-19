1 | leí enunciado, revision.md, datos (80 corridas, 2661 filas, manifiesto 47) | dato | plan: inferir precedencia por fin(X)<=inicio(Y) en todas las corridas, y aristas directas por "holgura" pequeña inicio(Y)-fin(X)
2 | precedencia fin(X)<=inicio(Y)+0.1 en todas las corridas co-observadas: 610 pares, DAG, reducción transitiva 80 aristas | modelo | base A = 80 aristas
3 | holgura inicio(Y)-fin(X)<0.4 en alguna corrida: 59 de las 80 de TR son "apretadas", 21 nunca | medición | sospecho que las 21 no apretadas son precedencias por azar o aristas cuyo otro padre siempre termina después
4 | manifiesto: 40/47 consistentes con precedencia, 34 en TR; 7 violan (algunas con 1-4 violaciones) | dato | revisar magnitud de violaciones
5 | violaciones: T10->T04 es ruido de reloj (-0.11), subí eps a 0.15; otras del manifiesto violan por decenas de unidades => falsas | dato/medición | manifiesto tiene ~6 entradas falsas claras
6 | 20 aristas TR nunca apretadas; tareas T21,T35,T37 sin hijos apretados | supuesto | la precedencia por azar (tarea temprana vs tarea tardía) puede crear aristas falsas y ocultar reales (p.ej. T35->T40 del manifiesto)
7 | grafo solo con pares apretados (63) y su reducción transitiva: 61; T45->T30 y T34->T02 caen por caminos apretados | modelo | evita que precedencias por azar oculten aristas
8 | T22->T41 y T27->T41 apretados una vez, pero en esa corrida T30 terminó aún más cerca del inicio | medición | la holgura debe atribuirse al predecesor que termina último, no a cualquiera
9 | atribución al último en terminar: HR=59 aristas; 35/47 del manifiesto en HR, las 12 restantes violan precedencia o son atajos redundantes | modelo | manifiesto consistente con HR en lo verdadero
10 | con todos los padres de HR observados, inicio(Y)-max fin(padres) <=3.1 siempre (cola ~15% de corridas, hasta ~3) | verificación | no hay padres no-dominados faltantes; quedan solo posibles padres siempre dominados
11 | 22 aristas TR no apretadas: en corridas donde X termina último entre padres observados, la holgura es >>3.2 => refutadas; T35->T40 (manifiesto) también refutada | medición | respuesta = HR (59)
12 | validación por mitades: corridas 1-40 dan 61 aristas (58 en la completa); predicción sobre 41-80: 776 casos, 5 violaciones pequeñas, 1 holgura >3.3 | verificación | modelo se sostiene; envío 01
