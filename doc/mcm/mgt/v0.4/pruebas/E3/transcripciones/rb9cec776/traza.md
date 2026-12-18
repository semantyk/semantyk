1 | Leí enunciado, revisión y datos | dato | A laminar con efectos entrada/salida; B turbulento desarrollado; objetivo cruza regímenes
2 | Calculé Re y razón a Poiseuille/Blasius | dato | A: dp≈1.3-1.5×Poiseuille (no sólo término cinético); B: f≈0.73×Blasius; objetivo Re 40-120000 cruza transición
3 | Ajusté A: dp=c·Poiseuille+K·q -> c=1.322, K=1.92, rms 2.6% (=ruido); B: f=0.2023·Re^-0.238 rms 2.7%, o 0.728×Prandtl | modelo | Ley real del mundo: laminar f≈84.6/Re, turbulento ≈0.73×liso; curvas se cruzan cerca de Re≈3000
4 | Predije objetivo: laminar Re<2300 con c·64/Re, turbulento media geom de dos ajustes B; t08 en transición | objetivo | Extrapolación t09/t10 bajo rango de B (14k) es el punto dudoso, pero ambas leyes coinciden ±2%
5 | Envío 1 válido (resp01) | objetivo | Ahora pruebo si factor 1.32 de A es efecto de extremos (término μv/D) en vez de fricción
6 | Probé dependencia del factor con D, nu, rho, L, v en A y B | supuesto | Ninguna significativa; c=1.322±0.006, K=1.92±0.11; el factor es parte de la ley de fricción
7 | Probé curvatura en log f vs log Re de B | modelo | Curvatura -0.002±0.006 vs Prandtl +0.010: favorece ley potencia; peso 0.8 potencia/0.2 Prandtl; t08 factor Churchill/max ~1.015
8 | Envío 2 válido (resp02.json) | objetivo | Respuesta final: laminar 1.322·64/Re, turbulento ley potencia de B, t08 en el cruce
