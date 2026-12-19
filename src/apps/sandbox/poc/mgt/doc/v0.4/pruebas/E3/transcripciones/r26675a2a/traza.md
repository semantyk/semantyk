1 | Leí instrucciones, enunciado, datos (A 45 filas r=0.008/0.012; B 45 filas r=0.016/0.022; 12 consultas r 0.032-0.047, L 0.11-0.21, T 4.5-35.6) | dato | Hipótesis: correcciones de extremo (~0.61 r abierto), offset de escala en A, quizá dispersión por capa límite viscotérmica ~1/(r√f)
2 | c0 ingenuo por radio: A 308.9/306.6, B 312.6/309.8 | medición | Discrepancia depende del radio → corrección de extremo; A además más baja → offset de escala
3 | Ajuste conjunto log f: c0, kA, bA(offset escala A), kB, g(dispersión 1/(r√f)) | modelo | rms 0.148% ≈ ruido; g=-8e-5±9e-5 (nulo); c0=319.86, kA=0.52±0.07, bA=18.45 mm, kB=0.550±0.013 (≠0.6133)
4 | Ajustes separados: B solo c0=319.93±0.25, kB=0.555±0.015; A solo c0=319.74, kA=0.53±0.08, offset 18.2±1.1 mm; escala multiplicativa rechazada (rms 0.43%) | modelo | Montajes reconciliables con c0≈319.8; offset aditivo de la varilla ≈18 mm; kB=0.6133 fijo empeora B (rms 0.158 vs 0.136)
5 | Probé dependencia en ka del extremo (k2) y dispersión física g=1.6e-3 en B | modelo | k2=0.02±0.08 (nulo); g físico empeora (rms 0.162) → generador sin dispersión ni ka; corrección constante
6 | Decisión: k compartido entre extremo abierto de A y de B (mismo tubo sin brida) | supuesto | ajuste conjunto k=0.549±0.013, offset 18.1 mm, c0=319.83; rms igual que con k separados
7 | Predicción con L real (sin offset), k=0.549 común; propagación de covarianza (0.16–0.56%) + 0.5% de modelo + 0.15% ruido | objetivo | alternativa k=0.6133 daría −1.1% a −3.1%; elijo ajuste empírico
8 | Comprobación a mano q01: c=325.23, Leff=0.13727 → f=1776.9 Hz, coincide | medición | cálculo verificado
9 | Envié resp01.json (intento 1/8, formato válido) | objetivo | doy por buena la respuesta; no hay datos que justifiquen cambiar el modelo
