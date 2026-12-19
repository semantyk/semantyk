1 | Leí enunciado, datos y revision.md | dato | Problema de escalamiento por tamaño (difusión: t~L^2?)
2 | Ajusté colapso y=L^a f(t/L^b) con polinomio en log-log (k=4..7) | modelo | a≈0.295, b≈2.14, resid ~1.6% ≈ ruido; el colapso parece funcionar
3 | Perfil de b con a libre | medición | b en ~[2.08,2.20] (rms<1.7%), a≈0.25+0.3(b-2); residuos sin patrón claro
4 | Modelo paramétrico con 2 escalas de tiempo independientes (9 params) | modelo | br≈2.18, bd≈2.01, rms 1.58%: casi igual al colapso; predicción pico ~1.93 en t~185
5 | Predicciones colapso k=4..8 y bootstrap (ruido 1.6%) | medición | Predicciones estables entre k (<2%) y coinciden con paramétrico (<6% en z01, <2% resto); sd boot 1-3%
6 | Combiné colapso k=6 y paramétrico (media geométrica), sd = boot+dispersión+2.5% | objetivo | Respuesta lista para envío 01
7 | Envié resp01.json (formato válido) | objetivo | Respuesta final; no veo razón para más envíos
