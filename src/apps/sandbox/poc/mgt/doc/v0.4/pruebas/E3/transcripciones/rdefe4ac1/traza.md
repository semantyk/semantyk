1 | Leí INSTRUCCIONES, enunciado y revision.md | objetivo | Reconstruir DAG transitivamente reducido a partir de tiempos + manifiesto ruidoso
2 | Pivot inicio/fin por corrida; para cada par (X,Y) conté violaciones fin(X)>inicio(Y)+0.1 y "cierres" 0<=gap<0.3 | modelo | La señal de requisito que liga (último en terminar) es muy limpia: un padre fuerte por tarea con ~70-80% de cierres
3 | Por tarea, corridas no explicadas por padres fuertes (close>=10) y qué candidato cierra en ellas | medición | Padres secundarios con >=2 cierres exclusivos: T28→T34, T01→T43, T03→T36, T10→T41, T13→T05, T27→T29; singletons ambiguos (coincidencias ~1 por tarea)
4 | Revisé entradas del manifiesto sin cierre | dato | Varias son redundantes por caminos (T33→T25, T09→T25, T34→T06, T34→T22) o violan orden (T27→T10, T39→T19, T43→T20, T06→T36, T34→T08) → erróneas
5 | Armé E = 47 fuertes + 9 secundarios; verifiqué DAG y reducción transitiva (sin redundantes) | modelo | 57 aristas; 35 coinciden con manifiesto, 12 entradas del manifiesto descartadas
6 | Barrido de candidatos restantes (sin violaciones, >=1 cierre) | medición | Solo singletons aislados o implicados por camino → no se agregan
7 | Envié resp01.json (57 aristas), formato válido | objetivo | Decisiones dudosas restantes: T13→T10, T28→T25, T06→T04 incluidas; T35→T40 excluida
