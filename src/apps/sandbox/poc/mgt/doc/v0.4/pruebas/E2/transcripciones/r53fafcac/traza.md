1 | Leí INSTRUCCIONES, metodo.md, enunciado y datos | dato | Problema: interpolar entre ley lineal y cuadrática; consenso y=ax+bx² es sospechoso
2 | Ajusté consenso y 4 alternativas en log | modelo | Consenso rechazado (chi2 432/22); término intermedio x^~1.7 o cruce n~0.67 ajusta (chi2~21)
3 | Ajusté cada régimen por separado | medición | Lento: y≈0.186x+1.0x² (curvatura que el consenso no tiene); rápido: 0.336x²(1+0.88x^-0.31) → término intermedio ~x^1.7 coherente con ajuste conjunto abcpow
4 | Probé 4 familias más (Clift-Gauvin-like, saturación, cruce+x^1.5) | modelo | Solo abcpow y CG ajustan (chi2~20); coinciden ±4% en la zona; consenso queda 15-25% bajo en el centro
5 | Bootstrap paramétrico (300) de abcpow y CG, promedio geométrico, sd=bootstrap+discrepancia | medición | Predicción 13-45% sobre el consenso; sd relativa 2-15%
6 | Envié resp1.json (intento 1/8, formato válido) | objetivo | Acepto C=ax+bx²+cx^1.71 como provisional
7 | Cierre MGT | otro | Barrera: forma inicial (consenso de suma de leyes límite) tomada por global; FI-01 desenfocó el supuesto "solo dos términos" y TR-01 agregó un término intermedio x^p que predice exceso medible en la zona; la falla del consenso ya era visible en la curvatura dentro de cada régimen (IS-02)
