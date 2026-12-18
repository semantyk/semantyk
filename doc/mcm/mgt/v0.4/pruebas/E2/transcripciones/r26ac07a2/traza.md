1 | Leí instrucciones, método MGT y enunciado; hora inicio 11:42 | objetivo | Forma: H = E + A (A=autoconsumo); falta A en zona X
2 | Leí los 5 CSV | dato | 7 regiones de zona X tienen padrón (E+P directo); 18 requieren modelar A con covariables
3 | Comparé A=H−E con padrón en 5 regiones con ambos | medición | P/A ≈ 0.88–1.14, dentro de ~1.3σ; sin sesgo claro, pero 3 rurales con P>A
4 | Tabulé A/pob y A/E vs rural e ingreso | dato | A crece fuerte con rural (convexa), baja con ingreso (R19, R22, R29 bajos); modelo log-lineal candidato
5 | LOO-CV de 24 modelos (base pob/E, lineal/log, términos) sobre 25 regiones con H | modelo | log(A/E)~rural+log(ingreso) da error H ~1.4%, al nivel del ruido muestral de H (1.5%); modelo basta
6 | Predije P con el modelo ajustado sólo con H | medición (IS-06) | P/pred = 0.94–1.04, media 1.00: padrón y encuestas son la misma forma A; no hay sesgo; dispersión intrínseca del modelo ~2.7%
7 | Ajuste conjunto WLS/ML de log(A/E) con H y P (σ conocidas + τ intrínseca), 4 variantes | modelo | τ≈0.9%: relación casi determinista; variantes con q/interacción no mejoran AIC; me quedo con la lineal
8 | Predije zona X (y=E+A, combinando P donde existe) y guardé resp1.json | objetivo | error in-sample vs H 1.27% ≈ ruido de H; R20 (ingreso 4.26) es extrapolación, revisar
9 | Comparé las 4 variantes del modelo en regiones extremas (R20, R24, R45…) | modelo | diferencias <2% de A (<0.5% de y): forma robusta; no hace falta cambiar
10 | Envié resp1.json (intento 1/8, formato válido) | objetivo | cierro: no hubo hueco que exigiera más operaciones
11 | Cierre MGT | otro | Barrera: definiciones distintas (H amplia vs E estricta); componente: foco/forma inicial; operación: reconocer la forma compartida A=H−E=P (IS-02, IS-06) y modelarla con covariables; la medición de H (1.5%) acota el error alcanzable
