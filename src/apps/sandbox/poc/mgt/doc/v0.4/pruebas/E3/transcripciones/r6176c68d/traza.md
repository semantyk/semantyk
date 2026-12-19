# Traza
1 | Leí INSTRUCCIONES, enunciado, revision y los 3 CSV | datos | A parece bajar con cobertura; B parece bajar con viento; censo solo cubre cobertura y viento bajos (extrapolación)
2 | Regresión log(conteo/N) en censo | medición | A: int -0.49, cov -0.45, viento 0; B: int -1.01, cov 0.04 (≈0), viento -0.53
3 | Pendiente intra-sitio en muestreo (N fijo) | medición | B vs viento -1.87 (mucho más fuerte que en censo → no lineal); A vs viento ≈0. Censo no basta: hay que usar muestreo para la forma a alta cobertura/viento
4 | Modelo conjunto: log N_i latente (muestreo) + N censo fijo; A=N·exp(h(cob)), B=N·exp(f(viento)+k·cob), h,f lineales a trozos 6 nodos, WLS en log | modelo | chi2/dof≈1.02; h cae fuerte >0.4 (−2.63 en cob=1); f cae a −2.83 en viento=1; k=−0.007±0.07 → B no depende de cobertura
5 | Reajuste con 11 nodos | modelo | chi2/dof 1.015; h y f suaves (forma sigmoide); estimaciones casi iguales a 6 nodos
6 | Diagnóstico de residuos en muestreo por mitades de cobertura | medición | sin dependencia residual de A con viento ni de B con cobertura (pendientes <0.02) → supuesto separable se sostiene
7 | Predicción objetivo: N = suma conteos / suma p(cob o viento); sd = incertidumbre de parámetros (4000 sorteos, modelo con k libre) + Poisson+tau | objetivo | N entre 1612 y 4352; sd relativa 4–9 %
8 | Envío 01 (resp01.json) | objetivo | formato válido; doy por cerrado: modelo bien ajustado y supuestos verificados
