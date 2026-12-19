# Traza
1 | leí instrucciones, enunciado, revision.md y los 3 CSV (12:26) | datos | hipótesis: campo = eta * media temporal de g(Tm + A sen) (Jensen); lab solo cubre 10–14 °C, hay que extrapolar g hasta ~34 °C
2 | ajuste exponencial separado: lab b=0.158 (se~0.03), campo con Jensen (I0) b=0.117, resid campo sd 0.034 | modelo | campo ajusta bien con exp; pendientes difieren ~1.4 sigma; con b común eta saldría >1 (incoherente) → sospecho curvatura (g no exponencial) o solo ruido del lab
3 | ajuste conjunto (lab 15%, campo 4%, eta libre) de exp, log-cuadrático, Arrhenius, Ratkowsky, lineal | modelo | exp gana (chi2 44.7/50 pts, eta=0.72, b=0.1175, g(12)=0.1415); log-cuad da c≈0; Arrhenius casi igual; Ratkowsky/lineal rechazados. Pendiente del lab era ruido, no contradicción
4 | predicciones con exp, log-cuad y Arrhenius + incertidumbre por covarianza (Monte Carlo) | medición | exp y log-cuad casi idénticas (c=0.0000±0.0003); Arrhenius difiere ~4% en i01/i02 pero exige c≈-0.00044 (1.5 sigma) y peor chi2 (+2.5) → uso exp
5 | residuos: campo sd 0.034 sin correlación con A (-0.04) ni Tm (-0.01); lab sd 0.168, media 0 | medición | modelo exp+Jensen+eta=0.72 consistente con ambas fuentes; no hay señal de óptimo térmico hasta ~35 °C
6 | escribí resp01.json (exp, sd con piso) y revision/01.md; envío 1 | objetivo | listo para enviar
7 | envío 1 aceptado (formato válido); me quedo con él | objetivo | sin evidencia para cambiar el modelo; termino
