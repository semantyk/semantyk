1 | Leí instrucciones, enunciado y datos | dato | A parece depender de cobertura y no de viento; B depende fuerte de viento; censo solo cubre cobertura y viento bajos -> extrapolación es el riesgo
2 | Efectos fijos por sitio + spline en viento sobre log B; intercepto de sitio vs cobertura | modelo | B no depende de cobertura (pendiente 0.07) y N no depende de cobertura; efecto viento plano hasta ~0.2 y luego cae fuerte (factor 0.165 a w=1): no lineal
3 | log A - alpha_B vs cobertura | modelo | A plano (~0.47) hasta c~0.35 y luego cae ~2 en log a c=1: forma logística; A no depende de viento (pendiente -0.004)
4 | Ajuste conjunto logístico (A~cobertura, B~viento, N libre en muestreo, fijo en censo) | modelo | chi2/dof 2.2 y residuos de A con patrón por bins de cobertura -> la logística no captura la forma; paso a curva flexible por tramos
5 | Curva por tramos (nodos 0.1) en log pA(c) y log pB(w), N libre muestreo, censo fijo | modelo | chi2/dof 1.01, residuos por bins ~0; cambia z02 +9%, z05 +20%, z06 +13% vs logística
6 | Sensibilidad a nodos (0.05/0.1/0.2), suavizado (0.1-10) y tau (0.03-0.05) | medición | estimaciones estables, máx. variación ~4% (z02, z06 en zona de caída fuerte de pA)
7 | Chequeo N muestreo vs cobertura | supuesto | pendiente log N~c = 0.08, media 3193 vs censo 2830: consistente con N independiente de cobertura y B sin efecto de cobertura
8 | Construí resp01.json (sd = parámetros + Poisson + dispersión entre variantes + 3%) | objetivo | listo para revisar y enviar
9 | Envié resp01.json (intento 1/8, formato válido) | objetivo | doy por buena la respuesta; variantes estables ~4%
