1 | Leí instrucciones, método y enunciado | objetivo | y_amplia = estab + autoconsumo; el hueco es estimar autoconsumo donde no hay padrón
2 | Inspeccioné los CSV | dato | zona_x: 7 regiones con padrón (directo), 18 necesitan modelo de autoconsumo con covariables
3 | Comparé padrón vs (hogares−estab) en 5 regiones con ambas | medición | diferencias consistentes con ruido (chi2≈6/5); no veo sesgo sistemático claro del padrón
4 | LOO-CV de modelos de tasa de autoconsumo (por población, por estab, log) vs frac_rural e ingreso | modelo | error ~1.2% de Y; log(tasa)~fr+ln(inc) y ae~fr+fr2+fr·lninc son los mejores; ruido de hogares domina la CV
5 | Probé log(A/estab) ~ fr + ln(ingreso) con pesos de error de medición | modelo | redchi2≈1.2-1.3: el modelo explica todo salvo ruido; error LOO en regiones con padrón ≈0.25% de Y. Elijo esto
6 | Predije zona X promediando 3 variantes; padrón vs modelo en 7 regiones con |z|<1 | medición | modelo validado fuera de muestra; R20 (ingreso 4.26, fuera de rango) tiene sd 2.2% por desacuerdo entre variantes
7 | Pesé variantes por AIC (ln(ingreso) lineal pierde peso) | modelo | R20 baja de 208.5k a 206.2k; sd 1.5%
8 | Envié resp.json | objetivo | — 
9 | Cierre MGT: barrera = autoconsumo no observado en 18 regiones; componente forma inicial (dos definiciones); operación: agregar forma (modelo log-razón autoconsumo/estricta con covariables) validada con padrón; frontera: extrapolación en ingreso bajo (R20)
