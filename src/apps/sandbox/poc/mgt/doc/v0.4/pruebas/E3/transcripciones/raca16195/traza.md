1 | Leí INSTRUCCIONES, enunciado, revision.md y datos (12:15) | dato | Escalón da 2 combinaciones (a=R1C1R2C2, b=R1C1+R2C2+R1C2); |Z| da R1(+cable), C1+C2 y dos más; "cables de prueba" sugiere resistencia serie extra Rc
2 | Ajuste conjunto escalón+|Z| sin resistencia de cables | modelo | chi2 Z=865 para 18 puntos, residuos con patrón: el modelo ideal no explica |Z|
3 | Añadí resistencia serie Rc de cables al modelo de |Z| | supuesto | chi2 Z=9.5/18, step 51/61; Rc=3.13±0.10 kΩ; R1=2.93,C1=0.99,R2=4.99,C2=6.66; el sesgo de los cables era la clave
4 | 400 arranques aleatorios del modelo con Rc | modelo | Mínimo global único (chi2 60.6); siguiente mínimo chi2>4700; no hay ambigüedad
5 | Sensibilidad: offset de línea base en escalón e inductancia serie de cables | supuesto | Cambios <1% en todos los parámetros; L≈0 y offset≈0.002; conclusión estable
6 | Bootstrap paramétrico 200 réplicas | medición | sd: R1 0.10, C1 0.026, R2 0.092, C2 0.053, Rc 0.10; uso estas inflando ~20% por modelo
7 | Envié resp01.json (intento 1/8, formato válido) | objetivo | Respuesta final: R1=2.927, C1=0.991, R2=4.993, C2=6.661
