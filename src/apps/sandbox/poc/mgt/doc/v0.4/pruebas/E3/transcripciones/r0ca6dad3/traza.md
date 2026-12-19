1 | leí enunciado, datos, revision.md | dato | lab solo cubre 10-14 C; consultas a 20-32 C -> extrapolación; estanques 12-27 C con amplitud dan info de forma (Jensen) y escala confundida con eficiencia
2 | ajuste exp en lab: b=0.158 (sd resid log 0.165) | modelo | pendiente log noisy por rango estrecho
3 | correlación Tm-amplitud en estanques = 0.95; log tasa ~ Tm + A^2 da b=0.119 y coef A^2 0.0029 ~ b^2/4 | dato/modelo | la curvatura aparente en estanques puede ser Jensen; hay confusión Tm/A; lab b 0.158 vs estanque 0.12 -> posible g no exponencial
4 | ajuste conjunto lab+estanques con promedio sinusoidal numérico, eficiencia libre; modelos exp, logquad, Ratkowsky, potencia, lineal | modelo | exp gana claramente (chi2 44.7 vs >150); logquad da c~0; b=0.1175, eff=0.72
5 | logquad c=2e-5±2.6e-4; modelo con óptimo térmico da Tmax 38.5 sin mejora (chi 44.59 vs 44.70) | modelo | g es exponencial en todo el rango 10-35; no hay evidencia de óptimo
6 | bootstrap paramétrico 300 réplicas (exp y logquad) | medición | sd relativa ~4-5% individuales (dominado por eficiencia/lab), ~1-1.5% estanques
7 | residuos: lab sd 0.168, corr con T 0.30 (lab prefiere pendiente mayor, ~1.3 sigma); estanques sd 0.034 sin patrón con Tm ni A; mayor P01 0.079 | medición | modelo exp + Jensen (I0(bA)) adecuado; verifiqué e04 e i01 a mano con fórmula cerrada
8 | preparo respuesta: y de modelo exp conjunto, sd = bootstrap logquad x1.2 | objetivo | listo para enviar
9 | escribí revision/01.md y envío resp01.json | objetivo | -
10 | envío 1 válido (formato) | objetivo | termino; sin más cambios justificados
