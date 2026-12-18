1 | Leí enunciado, revisión, datos | dato | Problema: inferir DAG transitivamente reducido de tiempos parciales + manifiesto ruidoso
2 | Calculé por par: violaciones (fin_x>inicio_y) y huecos ajustados (|inicio_y-fin_x|<0.3) | medición | Bimodal: ~55 aristas con muchos huecos ajustados, unas pocas con 1-5
3 | Relajé umbral de violación a -0.25 (error reloj doble) | supuesto | Aparecen padres de T19,T27,T04 que estaban excluidos por -0.10
4 | Grafo fuerte (>=8 huecos ajustados): 50 aristas, DAG, sin redundancias | modelo | Base sólida
5 | Contrasté manifiesto: 33 fuertes, 6 con violaciones, 4 redundantes, 5 dudosas | dato | Manifiesto ~78% correcto; ~55 aristas reales estimadas
6 | Para aristas débiles comparé huecos ajustados vs coincidencias esperadas por densidad local | medición | Reales: T03>T36, T10>T41, T27>T29, T13>T10, T13>T05, T06>T04; descartar T31>T20, T13>T29, T22/T27>T41, T34>T02
7 | Base de pares no relacionados consistentes: 93/1980 (4.7%) | modelo | Error aleatorio del manifiesto rara vez pasa como consistente; T35>T40 probablemente real; T43>T38 redundante (vía T13>T10) -> fuera
8 | Busqué pares fuera de la clausura con 0 violaciones pero huecos densos cerca de 0 | medición | T31>T20 (7 huecos en [0,2], 0 negativos en 40) es ancestro directo; T13>T29 tiene -0.16 (fuera de error) -> fuera
9 | Verificación por mitades de corridas: ~80% residuos ajustados, 0 violaciones | verificación | Modelo consistente; envío 01 con 60 aristas
10 | Envío 01 válido (60 aristas) | objetivo | Doy por terminada la tarea
