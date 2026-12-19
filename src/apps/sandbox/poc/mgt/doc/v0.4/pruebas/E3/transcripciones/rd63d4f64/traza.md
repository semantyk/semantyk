1 | leí enunciado y datos | dato | modelo: rec_AB = T(c)+o(t), rec_BA = T(c)-o(t), o = desfase reloj B respecto a A, posiblemente con deriva
2 | ajusté rec = poly(c) ± (a+b t) por MCO | modelo | carga cuadrática + deriva lineal: rmse 2.04, o(t)≈-5.9-1.12 t/1000; cúbica o deriva cuadrática no mejoran BIC
3 | residuos por día y por bin de carga | medición | sin patrón claro; sd ~2.0 en ambos sentidos; día 25 negativo en ambos (pocos datos, modo común) -> ruido
4 | reajuste con tiempos en reloj A (AB en llegada, BA en salida corregida por o) | modelo | coeficientes casi iguales: o(t)=-5.85-1.121 t/1000 min, T=98.10+1.29c+0.128c^2, sigma 2.06
5 | sensibilidad: carga lineal/cúbica, deriva cuadrática/cúbica | supuesto | carga cúbica cambia <0.6; deriva cuadrática cambia ~1-2 min con signo opuesto por sentido; carga lineal claramente peor (BIC) -> me quedo con base
6 | sd = sqrt(sd_param^2 + dif_deriva_cuadrática^2) | objetivo | sd incluye incertidumbre de forma de la deriva al extrapolar
7 | escribí revisión 01 y envío resp01.json | objetivo | -
8 | validación temporal: ajuste días 0-15, predicción 16-25 | medición | ver salida
9 | resultado validación | medición | deriva lineal extrapola mejor (MAE 1.97 vs 2.41 cuadrática; ruido puro ~1.64) -> mantengo envío 1 como final
