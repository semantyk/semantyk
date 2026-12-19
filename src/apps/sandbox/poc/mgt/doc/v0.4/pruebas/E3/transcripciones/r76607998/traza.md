1 | leí instrucciones, enunciado y datos | dato | modelo A=a1 ln(1+y/a2), B=b1 y/(1+y/b2), ruido multiplicativo; 6 patrones ruidosos (2%), 44 muestras precisas (0.4%)
2 | planteo ajuste conjunto (errores en variables): 4 parámetros + 44 y latentes, residuos en log | modelo | las muestras fijan la curva A-B (3 grados de libertad); los patrones fijan la escala de y
3 | ajuste conjunto por mínimos cuadrados en log (sP=0.02, sM=0.004), multi-arranque | modelo/medición | chi2=48.8 con 52 gl: el modelo encaja; a1=2.95,a2=14.5,b1=1.415,b2=12.66; y hasta ~160
4 | revisé residuos de muestras ordenados por B | medición | sin tendencia con y; residuos A y B anticorrelados (esperado, y latente absorbe); modelo bien especificado
5 | sensibilidad a sP/sM (0.01-0.04, 0.002-0.008) | supuesto | cambio máximo en y de 0.3%: el peso relativo no importa
6 | bootstrap paramétrico (300 réplicas) del ajuste conjunto | medición | sd lineal confirmada (diferencia <7%), sesgo <0.2%; uso sd lineal
7 | escribo respuesta.json y revision/01.md, envío 1 | objetivo | —
8 | envío 1 válido; no hay mejora justificable, me detengo | objetivo | respuesta final = envío 1
