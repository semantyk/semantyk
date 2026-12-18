# Traza
1 | Leí INSTRUCCIONES, enunciado, revision y los CSV | dato | Hipótesis: A depende de cobertura (visual), B de viento (acústico); censo solo cubre cobertura y viento bajos → extrapolación
2 | Pendiente intra-sitio de log A y log B contra viento en muestreo | medición | A no depende del viento (pend -0.004); B sí (-1.87): A↔cobertura, B↔viento
3 | Ajuste conjunto logN_i + hA(cob) / logN_i + hB(viento), lineal por tramos, N censo fijo | modelo | pA cae de 0.61 a 0.07 (sigmoide ~0.6), pB de 0.36 a 0.06; rms ~0.045 en ambos; la curva es no lineal, extrapolar del censo sería malo
4 | Logística escalada (3 par.) para pA y pB | modelo | rms sube a 0.071: mala forma. Descartada
5 | Lineal por tramos con 6/11/21 nodos | modelo | pA: meseta 0.6 hasta cob 0.4, cae a ~0.1 en 0.8, piso ~0.075 → logística con piso. pB ≈ 0.36·exp(-1.8 w²)
6 | Ajuste paramétrico: pA = piso+logística (piso .068, techo .585, x0 .557, s .10); pB gauss 0.364·exp(-1.81w²) o logística 4p | modelo | rms .046/.047 ≈ piecewise; ambas formas B dan mismas N objetivo (<1%): predicción robusta a la forma
7 | Validación: LOO en censo (N desde solo A o solo B) y 8 sitios muestreo retenidos | medición | error rel. medio 2.3% (A) y 2.1% (B), sesgo ~0; A→B residuo medio +0.011 sd 0.061: C se sostiene fuera de muestra
8 | Bootstrap por sitio (60) + ruido de 2 visitas (0.046/√2) para sd | medición | sd log 1.2–2.9% paramétrico; sd total ~3.5–4.5%
9 | Calibración ingenua solo con censo (pA .565, pB .335 constantes) | supuesto | infravalora z01–z12 en factor 3–8; log(NB/NA) corr .88 con cobertura: el desacuerdo es de A en cobertura alta y de B con viento alto
10 | Envío 1 (resp01.json) tras revision/01.md | objetivo | Formato válido; doy por final este envío
