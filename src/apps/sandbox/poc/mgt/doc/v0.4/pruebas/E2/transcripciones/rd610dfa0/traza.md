1 | leí INSTRUCCIONES, metodo.md, enunciado y datos | dato | 12 incógnitas (p0,p1 por subgrupo); estudio1 da 3+3 ecuaciones por edad, estudio2 2+2 por severidad: 5 ecuaciones para 6 incógnitas por brazo -> 1 dirección no identificada por brazo
2 | resolví sistema lineal y dirección nula con cotas [0,1] | modelo | el rango no identificado es enorme (p joven-grave de 0 a 0.97): hace falta una forma agregada (estructura) que cierre el hueco
3 | ajusté modelos aditivos (logit, lineal, probit, log) por brazo | modelo | todos ajustan (chi2~1, 1 gl); difieren hasta ~0.03 en algunas poblaciones (P08): el hueco es la estructura; mantengo varias formas vivas
4 | planeo posterior bayesiano: logit p = aditivo + interacción N(0,tau), tau con hiperprior | modelo | sd debe reflejar la dirección no identificada
5 | MCMC con tau~HalfNormal(0.5) | modelo/medición | medias se desplazan (P05 0.098 vs 0.074 aditivo) por cotas y prior; sd grandes (0.015-0.06): el resultado depende del prior en la dirección nula
6 | razono sobre el generador: logit p = base+edad+sev+t*(efecto+edad+sev) da aditivo-logit por brazo | supuesto | refuerza aditivo-logit como forma principal; chi2 1-gl compatible
7 | MCMC con tau 0.1 y 0.03 | medición | medias convergen al aditivo-logit; tomo tau=0.1 como estimación y sd inflada con la discrepancia logit vs lineal (incertidumbre de forma)
8 | envié resp1.json (aditivo-logit, tau=0.1) | objetivo | formato válido; cierro
9 | correspondencia | otro | barrera: dirección nula de rango (5 ec./6 incógnitas) en forma inicial; la rompió agregar la estructura aditiva compartida (TR-01); el efecto crudo quedaba encerrado por la mezcla de cada estudio (Simpson)
