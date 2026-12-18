# Traza
1 | Leí instrucciones, método MGT y enunciado; 11:50 inicio | objetivo | Problema: extrapolar un máximo no medido entre dos regímenes; error relativo medio.
2 | Vi los datos: bajo casi lineal, alto decreciente | dato | Hipótesis inicial: inhibición por sustrato tipo Haldane; hay que medir pendientes log-log.
3 | Pendientes log-log: bajo ~0.9 (bajando), alto -1.3 a -1.65 (bajando) | medición | Haldane (asíntota -1) no cabe; hace falta inhibición más fuerte que 1/x.
4 | Ajusté 9 familias en log-residuos | modelo | Haldane y MM·exp fallan; MM·Hill-inh, Hill·Hill-inh, x/(1+x/K)^p dan rms~0.011 (=ruido). Pico predicho entre 2.27 y 2.52: la incertidumbre es de modelo, no de ruido.
5 | Amplié a 15 familias con AICc y chi2 (ruido 1.5%) | modelo/medición | Mejor parsimonia: x/(1+x/K)^p (3 parámetros, chi2=12.8). Formas con exponente entero fijo fallan (chi2>48). Las buenas difieren ~8% en el pico (2.27–2.45).
6 | Decido: promedio de modelos (varias formas vivas, FI-05) + bootstrap paramétrico para sd | método | La predicción central será media ponderada AICc; sd = dispersión entre modelos + dentro.
7 | Envío 1: promedio AICc de 5 familias, sd 2–3.7% | objetivo | Envío válido. Peso dominado por familias de una escala (x/(1+x/K)^p); las de dos escalas (MM·Hill-inh) dan pico ~5% más alto.
8 | Pienso en supuesto oculto: "una sola escala" vs "dos procesos"; pruebo interpolación cúbica de Hermite en log-log y familia de dos escalas | supuesto | Busco una forma independiente de la familia paramétrica para verificar el centro.
9 | Hermite cúbico en log-log entre extremos (valor+pendiente locales) y familia flexible de dos escalas (6 parámetros, chi2=9.4) | medición independiente | Picos 2.28 y 2.33, coinciden con el promedio enviado (2.33). El centro es robusto a la forma; mantengo envío 1 como final.
10 | Cierre (paso 7) | correspondencia | Barrera: hueco de 1.5 décadas sin datos, forma desconocida. Bloqueo en forma inicial (Haldane, frontera = asíntota -1, encerraba). Rompió: varias formas vivas + promedio y verificación con interpolación no paramétrica. La falla más útil: Haldane y exponentes enteros rechazados por las pendientes de cola.
