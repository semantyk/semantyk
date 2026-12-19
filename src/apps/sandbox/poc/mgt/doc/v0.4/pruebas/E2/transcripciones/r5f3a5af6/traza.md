1 | Leí enunciado y datos | dato | Problema: clasificar candidatos con dos vistas ruidosas
2 | Conté solapes: |V1|=1330,|V2|=3180,|V1∩V2|=1101 | medición | Si V1 solo pierde: p2=0.828, V1\V2=229 cuadra; si V2 solo pierde p1=0.35<p2 contradice enunciado → V1 = solo pérdidas, V2 = con falsas
3 | Candidatos: 229 solo V1, 2079 solo V2, 577 en ninguna | dato | Los 229 de V1 son verdaderos seguros; hay que separar los 2079 y los 577
4 | Distribuciones de vecinos comunes (cn1 en V1, cn2 en V2) por grupo | medición | V2-only parece mezcla ~40-48% verdaderas; grupo 'ninguna' casi siempre tiene cn2>=1 (negativos difíciles a distancia 2)
5 | Grados por grupo y Louvain en V1 | medición | Grados de U ~ iguales a verdaderas (falsas con sesgo por grado); fuerte estructura de comunidades (mod 0.68): U 40% misma comunidad vs L 83% (inflado por fuga)
6 | Plan: cross-fit de comunidades por pliegues + PU logístico (L=V1 vs U=V2-only) | modelo | Necesito rasgos sin fuga para que L y U verdaderas sean comparables
7 | Cross-fit Louvain 5 pliegues: misma comunidad L=0.72, U=0.37, aleatorio=0.15, N=0.28 | medición | pi_U ≈ 0.385 (≈800 verdaderas en U); E≈2300, p1≈0.58; esperadas ~166 verdaderas perdidas por ambas
8 | Revisé vecinos comunes en V1∪V2 para N | medición | Todos los N tienen >=2 vecinos comunes en la unión: filtro de selección; para N comparo contra L restringido a cn_union>=2
9 | PU logístico cross-fit L vs U, razón de densidades por deciles | modelo/medición | Bins altos tienen U/L≈0.36-0.43 → pi≈0.39 confirma; separación moderada
10 | Envío 1: 229 seguras + U con post>0.35 (F1 esperado ~0.74 sin N) | objetivo | base asegurada
11 | PU para N: L(cn_union>=2) vs N | modelo/medición | Bin superior razón N/L=0.055 → pi_N <= ~0.05: N casi todo negativo; aporta poco. Me enfoco en mejorar separación de U
12 | Louvain ponderado sobre V1∪V2 (peso U=0.4) cross-fit | modelo | Misma-comunidad mejora (L .80 vs U .40); AUC L-vs-U logístico 0.715 → AUC verdad-falsa ≈0.85. Grafo parece SBM (~8 bloques)
13 | Plan: SBM de campo medio con canal de ruido (p1,p2,rho) ajustado por EM | modelo | Clasificador casi-Bayes-óptimo si la red es SBM
14 | Depuré SBM: orden de tipos de observación invertido en log-verosimilitud (colapsaba a 1 bloque) | modelo | corregido
15 | SBM K=6/8/10 con ICM+EM | modelo/medición | p1≈0.57, E≈2340, ~833 verdaderas en U (pi .40), N casi sin verdaderas (~3); AUC 0.73; K10 mejora ll ~190
16 | SBM K=9..16: K mayor sube ll y pi (sobreajuste); guardo K8,9,10,12,14 para apilar | modelo | sumpostU 833-970 según K
17 | Apilé SBM(promedio 5 modelos)+CN+comunidad+grados en PU logístico | modelo/medición | AUC cv L-vs-U 0.743 (vs 0.715 antes) → AUC verdad-falsa ≈0.90
18 | pi≈0.41 por bins superiores; óptimo de F1 esperado ≈ top 800 de U (umbral ~0.42); F1 esperado ~0.83. Envío 2 | objetivo | mejor que envío 1
19 | Distribución de grados V1: var 17.5 vs media 6.8; corr grado V1-V2 0.87 | medición | heterogeneidad de grado → probar DC-SBM con tasa falsa dependiente de nodo
20 | DC-SBM con tasa falsa ∝ g_u g_v | modelo/medición | Con g: pi=0.41 (coincide), AUC in-sample 0.749; sin g pi absurdo (1400) → falsas sesgadas por grado. Falta validar sin fuga (enmascarar pares)
21 | Validación enmascarando 20% de aristas: AUC held-out DC≈0.69, in-sample 0.745 | medición | Fuga grande en rasgos SBM; el 0.743 apilado está inflado. Haré SBM/DC con cross-fit completo (5 pliegues sobre L∪U, init Louvain sin pliegue)
22 | Cross-fit honesto 5 pliegues: SBM K8 AUC 0.718, DC 0.692 (DC sobreajusta), apilado 0.721 | medición | DC-SBM no ayuda; SBM simple + CN mejor
23 | SBM honesto K6/8/11 (0.70/0.72/0.70) apilado con CN+comunidad: AUC cv 0.721 | medición | ganancia real pequeña sobre logístico (0.715); comparo rankings
24 | Envío 3: 229 seguras + top 800 de U por ranking combinado (apilado con fuga + apilado honesto, solape 750/800) | objetivo | respuesta final; N excluido (pi_N≈0)
