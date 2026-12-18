1 | leí INSTRUCCIONES, enunciado, revision.md y los 3 CSV | dato | lab solo cubre 10-14 °C; consultas individuales a 20-32 °C: hay que extrapolar g(T) usando estanques (promedio de g sobre senoide, Jensen) y la eficiencia se identifica por solapamiento a ~12-14 °C
2 | ajuste conjunto lab+estanques con g=exp(polinomio), media sobre senoide numérica, eficiencia libre | modelo | exp lineal basta (término cuadrático ~0, chi2 44.7/47); b=0.117/°C, eff=0.72; pendiente solo-lab 0.158 es ruido
3 | predicciones con muestreo de covarianza (2000), exp vs cuad casi idénticas | medición | sd paramétrica: individuales ~4% (dominada por nivel del lab/eficiencia), estanques ~1%; inflo por riesgo de forma (extrapolación en amplitud y T)
4 | escribí revision/01.md y verifiqué a mano e01 e i01 | verificación | coinciden; envío
5 | envío 1 válido (resp01.json) | objetivo | doy por terminado; modelo bien soportado, no veo motivo para gastar más envíos
