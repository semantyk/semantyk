1 | Leí INSTRUCCIONES, enunciado, revision y los 3 CSV | dato | A parece depender de cobertura, B de viento; censo solo cubre cobertura/viento bajos -> riesgo de extrapolación
2 | Calculé pA=A/N y pB=B/N en censo | medición | pA~0.56 casi plano en cobertura 0.05-0.36; pB~0.29-0.39 baja con viento; censo no cubre viento>0.35 ni cobertura>0.36
3 | Inspeccioné muestreo: A estable dentro de sitio pese al viento, B varía fuerte con viento; en cobertura alta B>>A | dato | Supuesto: A=f(cobertura), B=g(viento), B no depende de cobertura (acústico)
4 | Pendiente intra-sitio de log A y log B vs viento | medición | A: -0.006 (nada); B: -1.8 -> A no depende de viento, B sí
5 | Ajusté g(viento) por trozos con efectos fijos de sitio (C+M), anclé con censo | modelo | pB(0)=0.358; g plano hasta 0.2, luego cae a 0.165x en viento 1 -> no lineal, extrapolar solo con censo sería error grave
6 | Estimé N_i de muestreo con B (pB(viento)), y pA_i=A/N_i vs cobertura | medición | pA baja sigmoide 0.58->0.075 en cobertura 1; NB sin tendencia con cobertura y pB0 sin pendiente con cobertura en censo -> supuesto B indep. de cobertura coherente
7 | Ajuste conjunto (mín. cuadrados en log): pA logística en cobertura, pB logística en viento, N libres en muestreo, N fijos en censo | modelo | pA(0.92)=0.082, pB(0.95)=0.071; residuos sin sesgo por tramos; coincide con versión por trozos
8 | Predije N objetivo = media geométrica de conteo/p(cov o viento); sd = paramétrica (delta) + ruido de visita/√2 + 0.03 extra de sitio | objetivo | y entre 1657 y 4404, sd relativa ~5%
9 | Comprobación de robustez: B con curva por trozos, A con logit local (kernel 0.06) | modelo | B coincide <1%; A local 1-3% más bajo en cobertura alta -> promedio ambos para A y subo sd
10 | Escribí revision/01.md y envié resp01.json (intento 1/8, formato válido) | objetivo | doy por buena la respuesta; no hay más señal que justifique otro envío
