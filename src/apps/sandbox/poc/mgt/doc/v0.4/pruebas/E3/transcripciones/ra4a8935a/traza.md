1 | leí enunciado, datos y revision.md | dato/objetivo | problema de desigualdad de Jensen: estanques promedian g sobre senoide; lab solo 10-14 °C; eficiencia η desconocida
2 | ajusté log g lineal a lab | modelo A | b_lab=0.158±0.031, ruido 16.5%: lab solo fija nivel cerca de 12 °C, pendiente pobre
3 | ajusté estanques ingenuo (sin amplitud) y con I0(bA) (media temporal de exponencial bajo senoide) | modelo B | b_naive=0.133, b_I0=0.1174±0.0012; resid 4.1%→3.3%: amplitud importa
4 | añadí término cuadrático en log g en estanques | modelo | q=1e-4±2e-4, sin curvatura: exponencial basta hasta ~35 °C
5 | ajuste conjunto C: g=a·e^{bT}; estanque = η·a·e^{bTm}·I0(bA) | modelo C | b=0.1174±0.0012, ln a=-3.365±0.040, η=0.721±0.028; chi2/n=1.07
6 | holdout: ajusté con estanques Tm<22 + lab, predije Tm>=22 | medición | error medio 2.9% (≈ruido 3.3%) vs 4.0% sin I0: C se sostiene
7 | predicciones MC; corrección +0.56% a individuales por posible sesgo de ruido aditivo-multiplicativo (mitad de σ²/2) | supuesto | incertidumbre individual ~4% (domina nivel lab), estanques ~1%
8 | cruce: A fija (b=0.158) predice B; B fija (b=0.1174) predice A | medición | A→B resid 21.5% sistemático (+27% Tm<17, −30% Tm>24): desacuerdo del lado de A (pendiente extrapolada); B→A resid 16.8% = ruido lab, pendiente residual 0.041 dentro de 1.3σ
9 | envío 1 (resp01.json) válido | objetivo | me quedo con C; no veo mejora que justifique más envíos
