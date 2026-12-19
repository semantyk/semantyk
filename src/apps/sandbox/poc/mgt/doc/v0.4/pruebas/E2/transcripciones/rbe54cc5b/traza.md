# Traza
1 | Leí INSTRUCCIONES, metodo y enunciado; hora inicio 11:42 | objetivo | Incógnita: 12 ATE = sum_s w_s (p1_s - p0_s); faltan p por subgrupo
2 | Conté ecuaciones: por brazo 6 incógnitas, 3 (edad, E1) + 2 (sev, E2) ecuaciones -> 1 grado de libertad por brazo | modelo | Problema no identificado sin supuesto extra; usar cotas [0,1] + modelo sin interacción
3 | Ajusté logit aditivo (edad+sev) por brazo por ML; residuos z<1 | modelo | Ajuste aceptable pero no único
4 | LP de cotas con igualdad exacta y p en [0,1] | medición | P03,P06,P09 tienen cotas estrechas y el logit aditivo cae FUERA (P09: 0.014 vs [0.060,0.110]) -> o el aditivo es falso o el ruido ensancha cotas; verificar con ruido
5 | Posterior con prior plano en [0,1]^12 + ruido binomial | modelo | Cotas exactas eran sensibles al ruido (P09 sd 0.054); prior plano da efectos por subgrupo extremos (+0.30,-0.22), poco plausibles; prefiero modelo sin interacción edad×sev
6 | Ajusté 5 enlaces sin interacción (logit, identidad, probit, log, cloglog) | modelo | Desviancias 1 gl todas <2: datos no detectan interacción; predicciones coinciden ±0.01-0.02 -> estimación robusta bajo supuesto aditivo
7 | Plan: logit saturado con prior N(0,0.3) en interacción edad×sev, MCMC, para y y sd | modelo | Hedge entre aditivo y saturado
8 | MCMC con sigma_interacción 0.3 y 1.0 | medición | Medianas se mueven ≤0.01-0.012 entre priors; sd crece 2-3x con prior ancho; elijo 0.5 como compromiso
9 | Envié resp.json (MCMC sigma 0.5, sd con piso 0.006); formato válido | objetivo | Respuesta provisional entregada
10 | Verificación independiente: crudos predichos por el modelo vs observados en ambos estudios | medición | Reproduce el cambio de signo (Simpson por mezcla de tratados) -> modelo coherente
11 | Resumen: dificultad = 1 gl no identificado por brazo; resuelto con supuesto de no interacción (suave); supuesto no comprobable con los datos (dev 1 gl < 2) | otro | Fin
