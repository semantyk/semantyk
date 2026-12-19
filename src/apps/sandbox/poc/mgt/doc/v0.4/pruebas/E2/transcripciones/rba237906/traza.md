1 | Leí INSTRUCCIONES y enunciado; inicio 11:42 UTC | objetivo | 12 incógnitas p[subgrupo,t]; datos dan 10 ecuaciones (5 por brazo) -> 1 grado de libertad por brazo
2 | Revisé los CSV | dato | estudio1 por edad (3/brazo), estudio2 por severidad (2/brazo); agregados redundantes
3 | Resolví sistema por brazo: rango 5, espacio nulo 1D; rango factible por [0,1] amplio | modelo | sin supuesto extra el efecto no está identificado; hace falta restricción estructural
4 | Ajusté modelos aditivos (sin interacción edad×severidad) lineal y logit por MLE | modelo | ambos ajustan bien (residuos < 1 sd); difieren en celdas graves del brazo tratado
5 | Ajusté 5 enlaces aditivos (lin, logit, log, probit, cloglog) | modelo | verosimilitudes casi idénticas (dif <1): no distinguibles; efectos difieren hasta ~0.03 (P08, P12) -> incertidumbre de modelo domina
6 | Bootstrap paramétrico (300) del modelo logit | medición | sd muestral ~0.004-0.007 por población
7 | Combiné enlaces con pesos (logit .4, probit .2, cloglog .15, lin .15, log .1); sd = raíz(muestral² + dispersión entre modelos² + 0.006² por posible interacción edad×severidad) | supuesto | estimación final centrada en logit aditivo
8 | Envié respuesta.json (intento 1/8, formato válido) | objetivo | doy por final; no hay información adicional que distinga entre modelos
