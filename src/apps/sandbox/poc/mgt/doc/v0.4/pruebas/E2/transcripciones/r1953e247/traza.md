1 | Leí enunciado y datos | dato | Consenso: y=a x + b x^2; hay que verificar curvatura en extremos
2 | Calculé y/x, y/x² y pendientes locales en cada régimen | medición | y/x crece en lento (0.184→0.211) y y/x² decrece en rápido (0.474→0.385): hay correcciones que el consenso no recoge
3 | Ajusté conjuntamente varios modelos en log (add, p-norma, Padé, a x+b x²+c x^m) | modelo | Consenso aditivo chi2=432/22 → rechazado; a x+b x²+c x^1.71 chi2=21/20 ajusta bien; predicciones intermedias difieren ~15-50% entre modelos
4 | Ajusté cada régimen por separado con término de corrección x^m | modelo | Ambos regímenes, independientes, piden corrección ~x^1.7 (lento m=1.75±0.19, rápido m=1.69±0.10); corrección x¹ en rápido excluida (chi2 43 vs 6). Sugiere tercer término intermedio común
5 | Perfilé el exponente m en y=a x+b x²+c x^m y promedié por verosimilitud | modelo | m=1.71 (chi2 20.9/21 gl); m<1.6 o >1.9 excluidos. Incertidumbre paramétrica en la zona ~1.5%; queda incertidumbre estructural
6 | Probé formas alternativas de cruce (potencia con crossover, término x^1.75 con ventana) | modelo | Las que ajustan (chi2≈21) coinciden con a x+b x²+c x^1.71 a ~1% en la zona; aumenta confianza; añado piso estructural 3% a sd
7 | Escribí respuesta JSON con promedio de modelos y sd=y·sqrt(sd_param²+0.03²) y envié | objetivo | —
8 | Envío 1/8 aceptado con formato válido | objetivo | Respuesta final: modelo de tres términos; consenso rechazado
