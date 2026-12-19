1 | Leí enunciado y datos | dato | Problema de cross-match con transformación similitud+reflexión y distorsión radial |
2 | Triangle matching de 60 brillantes + votos por vecinos | modelo | Mejor candidato: escala ~0.427, reflejado, 155 coincidencias a <2 u; escalas pequeñas dan falsos positivos |
3 | Refinar candidato 0.427 con modelo radial | modelo | No converge: residuo mediano 0.7 px A (esperado 0.2), pocas coincidencias <0.1; probablemente candidato falso |
4 | Hough en (escala, ángulo) de triángulos brillantes | modelo | Sin pico claro; cambio a fuerza bruta por pares de estrellas brillantes |
5 | Fuerza bruta 2 pares entre 15 más brillantes | modelo | Pico claro: 85 coincidencias (<1 u) vs 42 siguiente; escala 0.419, reflejado, ángulo -0.88 rad |
6 | Iteración de modelo radial polinomial (deg 3) | modelo | Distorsión grande (~16% en borde); residuo 1.5 px aún > 0.2 esperado; falta usar brillo |
7 | Ajuste de brillo en 41 pares seguros | dato/modelo | bB≈1.558 b1−0.567 b2−0.816, MAD 0.043 (≈error esperado 0.045): relación lineal basta |
8 | Emparejamiento iterativo posición+brillo, Hungarian, radial deg5 | modelo | 355 pares; sp=0.5 px (coincide con esperado ~0.49 para error combinado), sb=0.046 |
9 | Residuos por radio y no emparejados dentro del área de B | residuos | r>400 rms 1.0 px (modelo falla en borde); varios A brillantes sin par a 2-6 px con brillo casi exacto: pares perdidos en borde |
10 | Buscar candidatos no emparejados con brillo coincidente | residuos | Muchos A a r>427 con desplazamientos 3-15 px y |db|<0.05: la distorsión crece rápido en el borde y el polinomio no extrapola |
11 | Perfil observado g(r)=(zB-c)/(m zA) | modelo | g(r) suave, puramente radial (parte imag ~0), barril: 1.025 en r=55 a 0.878 en r=400 |
12 | Crecimiento hacia afuera por radio (rlim+15/iter), polinomio radial deg3 y deg5, tolerancia 4sp y 5sb | modelo | 499 pares, rms 0.35-0.4 px uniforme en todos los radios hasta r=676; deg3 y deg5 idénticos |
13 | Comprobar no emparejados cercanos y colas de residuos | residuos | Ningún no emparejado a <5 px del predicho; colas de pares: dp≤0.92 px, |db|≤0.146: separación limpia |
14 | Escribí respuesta (499 pares) y revisión 01 | objetivo | Listo para enviar |
15 | Envío 1 (resp01.json, 499 pares) | objetivo | Formato válido; doy por terminado |
