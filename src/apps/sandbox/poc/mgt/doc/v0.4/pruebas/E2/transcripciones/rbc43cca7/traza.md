1 | leí enunciado y datos | dato | objetivo: hogares = establecimientos + autoconsumo; falta modelar autoconsumo en zona X sin padrón
2 | comparé h-e con padrón donde coinciden (R03,R16,R22,R29,R32) | dato | consistentes dentro del ruido; A/pob crece con frac_rural
3 | regresiones log(A/pob) con LOO | modelo | ingreso importa (LOO ~11% en log); rural solo ~22%
4 | probé formas no lineales (aditivas, potencia, exp) | modelo | mejor: A/pob = exp(a+b*rural+c*ingreso), LOO MAE ~7.8% (padrón 6%)
5 | cambié la base de A de población a establecimientos | modelo | log(A/e)=a+b*R+c*I da LOO en padrón ~1.8%, al nivel del ruido del padrón: es la estructura correcta
6 | probé términos extra (R², I², log I, R·I, log R) | modelo | ninguno mejora claramente; me quedo con log(A/e)=a+bR+cI
7 | verifiqué sesgo hogares vs padrón con modelo solo-padrón | supuesto | sin sesgo (resid medio 0.7%, z rms 1.08); fuentes coherentes
8 | predicción E + A (A = modelo, o combinación padrón+modelo por precisión), sd por propagación | medición | sd ~0.4% del total; R20 extrapola ingreso bajo
9 | envío resp.json | objetivo | primer envío
