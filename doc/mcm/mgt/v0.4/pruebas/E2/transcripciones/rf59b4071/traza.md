1 | Leí instrucciones, método y enunciado; inicio 11:42 | objetivo | Modelo: A=g*y+c, B=f(y) con f(y)~y para y pequeño; beta de A, alpha de B
2 | Ajusté A solo: a x^b + c | dato A | beta=0.621±0.0065, cero c=0.84; A fija beta pero no alpha (ganancia libre)
3 | Ajusté B como ley de potencia pura | dato B | beta aparente 0.686 > 0.621 → no linealidad de B es expansiva, sesga beta
4 | Ajuste conjunto beta compartida, f(y)=y(1+k y) y variantes (cúbica, y/(1+ky), expm1) | modelo | alpha≈4.20–4.25, chi2/dof≈1.03; predicciones coinciden a ~1.5%; reconciliación: A da forma (beta), B da escala (alpha) vía f'(0)=1
5 | Bootstrap por forma de f y promedio de modelos | medición | sd ~1.2–2.2%; formas de f de 1 parámetro coinciden
6 | Familia f=y(1+k y^m) barriendo m | supuesto (forma de f) | m sí importa (m=0.5→alpha 3.73, m=1.5→4.35); chi2 favorece m≈1–1.5 → hay que integrar sobre m
7 | Promedio ponderado por verosimilitud sobre m∈[0.5,2.5] con sd de Jacobiano + dispersión entre m | modelo/medición | y(13)≈21.0±3%, y(0.08)≈0.885±2.3%; envío resp1.json
8 | Cierre (correspondencia MGT) | otro | Barrera: ningún instrumento solo da y verdadero (A sin escala, B sin linealidad). Reconciliación: A da beta, B da alpha vía f'(0)=1; la forma de f (exponente m) es la incertidumbre dominante, encerrada por la frontera de B (y≥9).
