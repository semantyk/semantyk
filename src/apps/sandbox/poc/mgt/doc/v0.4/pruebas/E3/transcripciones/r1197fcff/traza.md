1 | Leí instrucciones, enunciado y revision.md | objetivo | Problema de cross-match con transformación afín (posible reflexión) + distorsión radial en A
2 | Votación 2D (escala, ángulo) con pares de 120 brillantes | modelo | Sin pico claro: fondo demasiado alto, cambio a triángulos
3 | Emparejamiento de triángulos (200 brillantes, 8 vecinos) | modelo | Candidatos claros con orientación invertida: B está reflejado respecto a A
4 | Afín por mínimos cuadrados con 17 candidatos | modelo | Todos consistentes (resid <0.6 u B); escala ~0.43 uB/pxA
5 | Iteración similitud reflejada + distorsión radial polinómica (3 términos) | modelo | Distorsión grande (~20% en r=500), rms 0.49 px > 0.3 esperado: polinomio insuficiente
6 | Polinomio radial de 6 términos, iterando emparejamiento tol 1.0 px | modelo/medición | 392 pares, dist media 0.39 px ≈ ruido esperado 0.35; cola 1-3 px algo por encima de azar
7 | Modelo de brillo B = f(b1,b2) (polinomio en color) en 392 pares | modelo/dato | Residuo de brillo σ≈0.044 (ok con errores); los candidatos a 1-5 px en r≈470-550 tienen brillo consistente → son verdaderos, falla la distorsión en bordes
8 | Emparejamiento conjunto posición+brillo con asignación húngara, tol 8→3 px, polinomio 6 términos | modelo | 499 pares; rms 0.51 px, crece en r>400 (0.55-0.75): la forma radial aún no se capta bien
9 | Probé 4, 8, 10 términos | sensibilidad | 492-499 pares, el exceso en bordes persiste → probar spline / analizar residuos radiales vs tangenciales
10 | Residuos radiales vs tangenciales por anillo | residuos | Tangencial ≈0.29 constante; radial crece en r>450 con media ~0 → amplificación del error por la pendiente de la distorsión, no sesgo del modelo
11 | Revisé sobrantes: B dentro del cuadro sin par y A sin par con B cercano y brillo compatible | medición | Solo A0405-B0456 (esquina r=677) faltaba en NK=10; NK=6 lo incluye → 499 pares
12 | Comparé conjuntos NK=4,6,8,10 | sensibilidad | 4,6,10 coinciden (±1 par de esquina); NK=8 pierde 7-8 pares de esquina por mala extrapolación. Elijo NK=6
13 | Escribí revision/01.md y envié resp01.json (499 pares) | objetivo | Formato válido; doy por terminado
