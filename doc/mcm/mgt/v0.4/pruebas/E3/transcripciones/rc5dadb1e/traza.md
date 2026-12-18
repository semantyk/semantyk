1 | Leí instrucciones, enunciado y datos | dato | Problema: detectabilidad A/B depende de cobertura/viento; censo solo cubre cobertura y viento bajos (extrapolación)
2 | Regresión log(conteo/N) en censo vs cobertura y viento | medición | A depende de cobertura (-0.45), no viento; B depende de viento (-0.53), no cobertura
3 | Pendiente intra-sitio de log B vs viento en muestreo | medición | -1.87 >> -0.53 del censo: efecto del viento no lineal; extrapolar linealmente desde censo sería un error grave
4 | Ajuste conjunto (N latente en muestreo, censo fija N) con splines/lineal/cuadrático/logit | modelo | Spline (sd resid 0.045) >> lineal (0.14); pA cae brusco entre cobertura 0.4-0.6; pB cae acelerado con viento
5 | Splines más finos con penalización y sigmoide paramétrica | modelo | Predicciones estables entre splines (±3%); sigmoide ajusta peor (0.07) y se descarta
6 | Residuos vs cobertura/viento/interacción y bootstrap por sitio (150) | verificación | Sin patrón residual (|r|<0.03); sd bootstrap 1.3-2.5% relativo
7 | Combinar incertidumbre: bootstrap + ruido conteo objetivo (0.03) + elección de spline (0.02) + supuesto B indep. de cobertura (0.05) | supuesto | sd relativa ~6-7%
8 | Escribí resp01.json y revision/01.md; verificación de formato y caso z01 a mano | objetivo | Listo para enviar
9 | Envío 1 aceptado (formato válido) | objetivo | Me quedo con este envío; el residuo ya está en el nivel de ruido
