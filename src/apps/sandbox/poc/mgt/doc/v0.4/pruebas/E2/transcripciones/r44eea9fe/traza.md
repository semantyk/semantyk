1 | leí enunciado y datos | dato | A: lineal desconocida (a*x^b+c); B: f(y) con f(y)~y para y pequeño; extrapolar a x<0.6 y x>12
2 | ajuste A: a*x^b+c | modelo | beta=0.621±0.0065; A no informa alpha (ganancia desconocida)
3 | ajuste B solo potencia | medición | beta aparente 0.686 > 0.621 => B es expansivo (lee de más a y grande)
4 | ajuste conjunto beta compartido, f(y)=y*(1+...) varias formas | modelo | alpha~4.20-4.27; formas quad/exp/hyp/cubic/pow chi2~1.05, sq peor (1.17, descartada); dispersión entre formas ~1-2%
5 | promedio de 5 formas, sd=cov+dispersión; envié resp.json | objetivo | predicciones bajas ~1.5% sd, altas ~2.2% sd
6 | envío 1/8 aceptado como válido; doy por terminado | objetivo | sin cambios
