1 | Leí instrucciones, enunciado y datos | dato | Problema de calibrar detectabilidad A y B (dependiente de cobertura/viento) con censo sesgado a baja cobertura/viento
2 | Inspección visual de visitas | dato | A estable entre visitas (no depende de viento) y cae fuerte con cobertura; B varía mucho con viento dentro de sitio, no parece caer con cobertura (M11 cob=1: B hasta 1354)
3 | Logit-regresión en parcelas censo | medición | pA≈0.57 baja con cobertura (-1.0), sin viento; pB≈0.35 baja con viento (-0.8), sin cobertura; pero rango censo es estrecho (cob<0.36, viento<0.35)
4 | Cálculo a mano M23 (cob .96, viento .03, B=1966) y M03 | supuesto B no depende de cobertura | pA a cobertura alta ~0.08-0.14: caída muy no lineal; extrapolar el ajuste del censo sería un error grande
5 | Ajuste conjunto NB con N libres en muestreo, pA(cob) y pB(viento) logit-polinomiales K=1..4 | modelo | AIC baja mucho con K (3815→3313); curvas no lineales tipo sigmoide; estimaciones z estables ~±5% entre K=2..4
6 | K=5,6 y K=4 con efecto viento en A y cobertura en B | modelo | AIC se estabiliza (3308-3300); aw≈0, bc≈-0.07 no mejora AIC: confirmo A~cob, B~viento; z estables (±3%)
7 | Residuos de Pearson K=5 por bins de cobertura/viento/tipo | medición | medias ~0, sd ~1, sin patrón; modelo adecuado. Construí respuesta promedio K4-6 con sd Hessiana+modelo+3%
8 | Escribí revisión 01 y envío resp01.json | objetivo | —
9 | Envío 1 aceptado (formato válido) | objetivo | Me quedo con este envío; estimaciones estables entre modelos
