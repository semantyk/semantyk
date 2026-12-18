1 | leí enunciado, método y datos | dato | y_amplia = establecimientos + autoconsumo; el cuello de botella es estimar autoconsumo donde no hay padrón
2 | exploré A=hog−est y padrón por pob | dato | A/pob crece con frac_rural y baja con ingreso; padrón ≈ hog−est en 5 traslapes (sin sesgo claro)
3 | ajusté tasa A/pob = exp(b·[1,rural,ln ingreso]) con LOO sobre A y padrón | modelo | log-lineal con rural+ingreso da ~1,2% de error en total; lineal peor
4 | miré residuos del modelo log | medición | dispersión intrínseca ~10%; residuos parecen correlacionar con e/pob (R37,R43 bajos)
5 | añadí ln(e/pob) como covariable | modelo | coef ≈0,93≈1 → A ∝ establecimientos·f(rural,ingreso); residuo baja de 10% a 7%, LOO 1,2%→1,0%
6 | predije zona X; en las 7 con padrón el modelo acierta al padrón en ±2% | verificación | validación independiente buena; combino padrón+modelo, sd 0,4–2,4%
7 | envié resp.json | objetivo | envío 1 de 8
