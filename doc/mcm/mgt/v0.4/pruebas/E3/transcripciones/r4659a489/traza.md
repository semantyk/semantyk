1 | leí enunciado, datos y revision.md | dato | sospecho corrección de extremo (~0.6r por extremo abierto), dispersión por capa límite en pared (∝1/(r√f)) y offset/escala en la varilla del émbolo (A)
2 | c ingenuo por tubo vs L | dato | c aparente crece con L en ambos montajes → corrección de extremo; A además más bajo → offset de la varilla
3 | ajuste conjunto c0, β·r por extremo abierto, K pared, dA offset, sA escala | modelo | mejor: c0=319.7, β=0.545, dA=+18.1 mm, K≈0, sA≈1; rms 0.16%/0.14% ≈ ruido
4 | probé β dependiente de ka (lineal/cuadrático) y residuos por grupo/T/L | modelo | sin tendencia detectable en ka≤0.46; β≈0.549±0.013 constante; residuos sin patrón
5 | comparé β constante vs Levine-Schwinger (ka) libre y fijo 0.6133; añadí K pared | modelo | const sse 1.98e-4 < LS-escalado 2.04e-4 < LS fijo 2.36e-4 (Δχ²≈17); K≈0 → generador sin pérdidas de pared; consultas con ka hasta 2.3 → la elección de β(ka) es la decisión más sensible (hasta 14% en q06)
6 | ajuste final c0,β,dA (K=0) + chequeo por montaje separado | modelo/medición | c0=319.83±0.20, β=0.549±0.013, dA=18.14±0.29 mm; B solo β=0.555, A solo β=0.526 → consistentes; q05 a mano 445.4 Hz ✓
7 | sd = paramétrica + término de modelo ∝ fracción de corrección de extremo y ka² | supuesto | sd grandes en q06/q10/q07 por extrapolación en ka
8 | envié resp01.json (β constante) | objetivo | formato válido; me quedo con este envío
