1 | leí enunciado, revisión y datos | dato/objetivo | modelo inicial: reg_AB = f(carga)+d(t), reg_BA = f(carga)-d(t), d = desfase reloj B-A posiblemente con deriva
2 | medí medias por día y regresiones separadas | dato | carga crece con el tiempo en ambos sentidos (confusión carga-tiempo); hace falta ajuste conjunto f(c) compartida ± d(t)
3 | comparé por BIC f polinomial grado 1-5 y d(t) grado 1-3 en ajuste conjunto | modelo | gana f cuadrática + deriva lineal (~ -5.8 -1.61 min/día), sd ruido 2.04
4 | residuos por sentido, por bloque de días y por carga | medición | sin patrón claro (medias <1 min), ruido ~2 min ambos sentidos; modelo (2,1) adecuado
5 | predije las 12 consultas con (2,1) y comparé con (2,2),(3,1),(4,2); verifiqué q01 a mano (119.3-57.2=62.1) | medición/modelo | diferencias entre modelos 1-2.7 min por extrapolación de la deriva; sd = SE parámetros ⊕ dispersión
6 | envío 1 (modelo 2,1) válido | objetivo | ahora valido por CV temporal el grado de la deriva
7 | CV temporal (cortes días 12/15/18, horizonte 12 días) | modelo | (2,1) tiene el menor MAE en los 3 cortes (≈ piso de ruido 1.6-2.2); mantengo envío 1 como final
