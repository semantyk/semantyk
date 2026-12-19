1 | leí INSTRUCCIONES, enunciado, revision.md y datos (12:26) | dato | A parece depender de cobertura (no de viento), B del viento; censo solo cubre cobertura y viento bajos -> riesgo de extrapolación
2 | ajusté modelo log: logA=logN+fA(cob), logB=logN+fB(viento), curvas lineales a trozos, N libre en muestreo, anclado con censo | modelo | fA cae de .60 a .07 (sigmoide), fB de .36 a .06; residuos ~0.045 sin patrón por cob/viento; z estimados ~1600-4400
3 | revisé residuos vs viento/cob/logN e interacción pendiente-B por cobertura | supuesto | sin efecto viento en A, pendiente de B igual en toda cobertura (-1.85..-1.93): B no parece depender de cobertura (no identificable del todo); leve exceso rA en N chico (C07) ignorado
4 | bootstrap por sitio (60 réplicas) de las curvas | medición | incertidumbre de curva en log ~0.015-0.024; estimaciones estables (cambio <1.5% vs ajuste base)
5 | estimación final: promedio ponderado (var=1/conteo+0.035²) de log(conteo)-log(f), sd total en log 0.05-0.08 | objetivo | coincide con promedio simple (<1.2%); listo para enviar
6 | escribí revision/01.md y envié resp01.json (12:31) | objetivo | envío 1/8 válido; me quedo con él
