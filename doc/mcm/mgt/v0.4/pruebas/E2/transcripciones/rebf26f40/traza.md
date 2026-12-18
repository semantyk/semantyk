1 | Leí instrucciones, enunciado y método | objetivo | Tarea: clasificar 2885 candidatos con dos vistas ruidosas; F1
2 | Conté vistas: v1=1330, v2=3180, ambas=1101; cand: 229 solo v1, 2079 solo v2, 577 ninguna | dato | v1 debe ser la vista solo-pérdida (si fuera la ruidosa tendría más aristas que v2); p2≈0.83; los 229 solo-v1 son verdaderos
3 | Features cn en G1 (LOO) y G2 por grupo | medición | 'none' casi todos con cn2>=1 (seleccionados como difíciles); falsas de v2 con grado similar a verdaderas (no uniformes); 'both' es muestra SCAR de verdaderas-en-v2 -> PU learning P=both U=v2only
4 | Medias de features por grupo | medición | grado no distingue (falsas con grado como verdaderas); la señal es vecinos comunes y es débil (56% de verdaderas con cn1>0)
5 | Louvain en G1/G2/B | modelo | Comunidades fuertes en G1 (Q=0.68, ~8 bloques), G2 Q=0.41 -> falsas probablemente cruzan bloques; modelo SBM candidato
6 | Fracción intra-bloque por grupo (bloques de G1) | medición | v2o intra 0.41 vs verdaderas ~0.83 vs azar 0.15 -> pi≈0.40 (≈825 verdaderas en v2o), T≈2330, p1≈0.57, faltantes en ambas≈170; 'none' tiene 169 intra (coincide)
7 | Fracción intra de verdaderas con holdout (0.73-0.74) y de azar ponderado por grado (0.158) | medición | pi_v2o≈0.42 (~880 verdaderas)
8 | EM de mezcla (celdas intra×cn1×cn2×cnb) en v2o con ref. verdadera=aristas de v1 (LOO, intra por holdout) y falsa=pares al azar ponderados por grado | modelo | pi=0.45 (~936 verdaderas), marginales ajustan razonable; F1 esperado en v2o≈0.78
9 | EM en 'none' con señuelos al azar con cn2>=1 | modelo | pi≈0.17 (~100) pero el cn2 de 'none' no ajusta (53% con cn2=2): la selección de señuelos es otra; revisar
10 | Histogramas de 'none' | dato | todos los 'none' tienen cnu>=2 en la unión (15898 pares así); 'none' = verdaderas faltantes con cnu>=2 + señuelos de ese conjunto -> condicionar ambas refs a cnu>=2
11 | EM 'none' con señuelos uniformes de cnu>=2 | modelo | ajuste casi perfecto con pi→0: 'none' son esencialmente señuelos; no declarar ninguno
12 | Envío 1: 229 solo-v1 + top 890 de v2o por EM (F1 esperado 0.83) | objetivo | línea base enviada; siguiente: mejorar bloques (mejor isología de la etiqueta intra)
13 | Louvain sobre G1 + 0.4·(solo-v2) | modelo | intra de verdaderas en holdout sube 0.74→0.83 con igual tasa en azar; usar co-asignación por pliegues para no sesgar
14 | EM con intra por co-asignación (pliegues) | modelo | pi=0.41 (~860), ajuste chi2≈74/60 celdas, F1 esperado 0.85 (antes 0.83); guardado sub2
15 | EM con tasa bloque-bloque (5 bins) | modelo | pi estable 0.41; F1 esperado 0.845, no mejora sobre la versión binaria; pi consistente entre modelos (0.41-0.45) refuerza el supuesto de falsas ponderadas por grado
16 | CN en grafo limpio (v1 + v2o con r>0.5) | modelo | F1 esperado 0.851, igual; la familia de features se satura
17 | Ensamble (promedio de r de 3 modelos), top 856 de v2o + 229 solo-v1, 0 de 'none'; enviado | objetivo | respuesta final; F1 esperado ≈0.85 según el modelo
18 | Cierre MGT: barrera = vista ruidosa sin etiquetas de falsas; se rompió con PU/mezcla anclada en las aristas de v1 (muestra SCAR de verdaderas) + bloques por pliegues; 'none' resultó ser señuelos (ajuste con pi=0) | otro | lección: la frontera de selección (cnu>=2) había que modelarla antes de mezclar
