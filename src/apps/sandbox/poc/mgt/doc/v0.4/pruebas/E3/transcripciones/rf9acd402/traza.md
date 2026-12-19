1 | leí enunciado, datos y revision.md | dato/objetivo | g(T) desconocida; lab solo 10-14 °C; estanques promedian g sobre seno y multiplican por eficiencia; hay que extrapolar a 20-32 °C
2 | ajusté lab solo log-lineal | modelo | pendiente lab 0.158 (Q10 4.9) pero muy ruidosa por rango 10-14
3 | ajuste conjunto exp/logquad/arrhenius/potencia/lineal/raíz/Eppley con promedio sinusoidal y eficiencia | modelo/medición | exp ajusta bien (chi2 lab 23.9/20, estanques 20.8/30), curvatura ~0, eficiencia 0.72; potencia/lineal/raíz descartadas
4 | covarianza y bootstrap paramétrico (150) para exp y logquad | medición | b=0.1175±0.0015 lo fijan los estanques (tendencia + efecto Jensen por amplitud); sd rel ~4.5% individuales, ~1-1.5% estanques
5 | revisé sesgo de ruido multiplicativo (log vs aritmético) en lab | supuesto | diferencia 1.3%; tomo punto medio: individuales x1.0067
6 | escribí respuesta y revisión 01 | objetivo | listo para enviar
7 | envié respuesta.json (intento 1/8, formato válido) | objetivo | doy por terminado
