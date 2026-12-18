1 | Leí instrucciones, método y enunciado | objetivo | Problema de extrapolación a zona intermedia sin datos; hay que elegir forma con pocos GL
2 | Paso 0: pendientes log-log locales en cada régimen | dato | bajo ~0.9 (no 1), alto -1.26→-1.6 y bajando: Haldane (asíntota -1) no cabe
3 | Ajusté 9 familias en log (sigma 1.5%) | modelo | Haldane chi2=5117 descartado; mm_pow_n(3p) chi2 12.8, mm_hill_inh 13.1, gen_haldane 17.8 buenas; picos 2.27-2.52: el hueco es la estructura del máximo (~10%)
4 | Ajusté 9 familias más (5 params, delta-método) y polinomios log-log grado 2-7 | modelo | Picos: polinomios 2.15-2.22, mecanísticos 2.27-2.52; AIC favorece mm_pow_n (V≈7) y mm_hill_inh (V≈5.01); dispersión estructural ~5-8% domina sobre la paramétrica (~1-3%)
5 | Probé si los mejores ajustes tienen parámetros redondos (posible forma verdadera) | supuesto | No: ninguna familia es la verdadera exacta; mantener varias formas vivas
6 | Promedio AIC en log de 9 familias; envié resp1.json | medición | pico ~2.31 en x≈0.44; media ponderada ≈ media simple (robusto); sd 2-5% + 2% estructural
7 | Probé modelos de dos procesos (suma de Haldanes, suma de dos MM×inhibición Hill2, producto) | forma inicial | suma MM-inhibidos ajusta (AIC 22.1) con pico 2.59: amplía la banda estructural hacia arriba
8 | Re-promedié con 10 familias; envié resp2.json (último válido) | medición | pico ~2.33; sd 2.5-6%; media ponderada ≈ simple, la elección de pesos no mueve el resultado >1%
9 | Cierre MGT | otro | Barrera: estructura del máximo sin medir (forma inicial); Haldane quedó encerrado por su asíntota -1; operación: varias formas vivas + promedio por balance AIC; la falla de Haldane enseñó que la pendiente alta (~-1.6) es la distinción clave
