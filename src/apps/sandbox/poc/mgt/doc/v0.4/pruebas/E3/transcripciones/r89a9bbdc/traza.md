1 | Leí enunciado, revisión y datos | dato | Sospecho que la cámara B rota; usar conservación de momento angular para detectarlo
2 | Derivadas Savitzky-Golay, L=r x v por órbita | medición | A: L constante (std ~5e-4). B: L correlación 1.0 con r^2 => cámara B rota
3 | Transformé B a marco inercial con omega=-0.06171 rad/s (igual en 3 órbitas); a=-a_r con SG; ajusté 12 formas | modelo | a r^2 baja de 0.785 a 0.594: inverso-cuadrado con corrección; extrapolaciones altas difieren x2 entre modelos
4 | Comparé chi2 con ruido fijo (A 1.5e-3, B 2.4e-4) y residuos por intervalo | modelo | powexp k r^-n e^{-r/L} (n=1.78,L=5.31) ajusta al nivel del ruido; resto con patrón sistemático
5 | Sensibilidad a ventana SG (21/4 vs 31/5) y modelos de 4 parámetros | medición | Predicciones estables (<1% bajo, <4% alto); elijo powexp promedio de ventanas
6 | Envío 01 (resp01.json) | objetivo | -
