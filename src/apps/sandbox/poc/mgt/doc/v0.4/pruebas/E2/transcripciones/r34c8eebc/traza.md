1 | Leí enunciado y datos | dato | Problema: interpolar máximo entre dos regímenes
2 | Pendientes log-log locales | medición | bajo ~0.9 (decrece), alto -1.3→-1.6: Haldane clásico (-1) descartado
3 | Ajusté 8 familias por MC ponderado en log | modelo | aceptables (chi2~12-18, 24 datos): MM×inhibición potencia, Haldane generalizado, Hill×inh; pico 2.29-2.52 -> incertidumbre de modelo ~5-10%
4 | Añadí familias (Hill+Haldane gen., potencia rota suave, MM×(1+x/Ki)^n, denominador cúbico) con multi-arranque | modelo | 6 familias con chi2 10-18; pico entre 2.26 y 2.52; denominador polinomial entero (chi2 31) descartado
5 | Decido promedio ponderado por AICc de las 6 aceptables, sd = dispersión entre modelos + paramétrica | supuesto | la incertidumbre dominante es de forma, no de ruido
6 | Envié resp.json (promedio AICc; pico ~2.35 en x~0.4; sd 3-5.4%) | objetivo | formato válido; doy por final este envío
