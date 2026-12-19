1 | Leí INSTRUCCIONES, enunciado, revision.md y cabeceras de datos | dato/objetivo | Registrado AB = T(carga)+o(t), BA = T(carga)−o(t); o = desfase reloj B−A, posiblemente con deriva
2 | Medias diarias: carga crece con el tiempo (r=0.96) en ambos sentidos; BA sube 110→202, AB casi plano | dato | Confusión carga–tiempo; hay que separar f(carga) y deriva o(t) con el signo opuesto en cada sentido
3 | Ajuste conjunto f(c) polinomial + o(t) polinomial, iterando tiempo en reloj A | modelo | f cuadrática (σ 2.05 vs 2.74 lineal); o lineal basta (AIC), deriva ≈ −1.62 min/día, o(0)≈−5.8
4 | Offset por día (26 bins) vs recta | modelo/medición | Residuos de la recta ≤1.4 min, sin curvatura; diffs diarias ~−1.6 ruidosas; deriva lineal confirmada, sin saltos
5 | Predicción con f cuadrática + o lineal vs o cuadrática | sensibilidad | Diferencia 0.8–2.2 min (≤1.5% de |y|); elijo lineal (AIC, residuos por día sin curvatura); sd = sqrt(sd_param² + Δ²)
6 | Escribí revision/01.md y envío resp01.json | objetivo | Comprobación manual q01 coincide
7 | Validación temporal: entreno días <15, pruebo días 15–25 | medición | Deriva lineal MAE 1.96 (≈ruido) vs cuadrática 2.07; confirma lineal, mantengo envío 1 como final
