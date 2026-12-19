1 | Leí instrucciones, enunciado, revisión y cabeceras de datos | dato/objetivo | Sospecho que la cámara B rota; plan: estimar Ω por conservación de L y ajustar a(r) con ley de potencias o similar
2 | Ajusté L = L0 - Ω r² por órbita | modelo/medición | A: Ω≈0 (L constante). B: Ω≈-0.0617 rad/s coherente en las 3 órbitas → cámara B gira; hay que pasar B a marco inercial
3 | Rotar B por Ωt y estimar a(r) con Savitzky-Golay, binned | medición | a_t≈0 y L const en ambas tras rotar; pendiente log-log ~-2.09 en A y ~-2.44 en B: exponente se endurece con r → no ley de potencia pura
4 | Probé Ω(t)=Ω0+Ω1 t | supuesto | Ω1≈0; Ω=-0.06171 rad/s constante, idéntica en B1-B3
5 | Ajusté 10 modelos de a(r) a aceleraciones SG | modelo | mejores: k r^-n e^-br, gauss, r2+c, yukawa; extrapolación en r=6.8 varía 0.0045-0.013 → necesito ajuste por integración de órbitas con ruido real
6 | Ajuste por integración de órbitas, modelo k/r²+c | modelo/medición | chi2/N≈4200 (residuos ~cm): o el modelo falla o no convergió; corro todos los modelos en paralelo
7 | Ajusté 7 modelos por integración | modelo/medición | solo lpow3 (cúbico en log) baja a chi2/N=8; exponente local n(r)≈1.80+0.18 r → sugiere k r^-n e^-br; Ω=-0.06174 confirmado
8 | Envío 01 de respaldo con lpow3 | objetivo | respaldo asegurado mientras corre powexp
9 | Ajuste por integración de k r^p e^-br (y con término r²) | modelo/medición | chi2/N=0.986, ~1 en las 6 órbitas; término extra =0 → modelo correcto; p=-1.7828, b=0.1862, Ω=-0.061712
10 | Envío 02 con powexp | objetivo | respuesta final
