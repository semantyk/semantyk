1 | leí instrucciones, enunciado y datos | dato | A parece depender de cobertura (sitio), B de viento (visita); censo solo cubre baja cobertura/viento -> extrapolación
2 | ajuste log-lineal en censo: pA~-0.45*cob, sin viento; pB~-0.53*viento, sin cobertura | medición | A afectado por cobertura, B por viento; rango censo estrecho
3 | M11 (cob=1) A=318, B=1354: con extrapolación lineal de pA, pB>1 | dato | pA cae mucho más que log-lineal a alta cobertura -> necesito forma flexible; supongo B solo depende del viento (acústico no se tapa con vegetación)
4 | GLM Poisson conjunto: logN libre por sitio, g(cob) para A y h(viento) para B lineales a trozos en log (6 nodos), escala por censo | modelo | pA cae de .61 a .06 (no lineal, fuerte >0.4); pB de .37 a .06; A sin efecto viento (aw=.014); dispersión ~2.3
5 | bajé penalización de suavidad (lam 1->0.01) | modelo | desaparece patrón de residuos por cobertura (A +0.57/-0.69 -> ~0); dispersión ~1.4; z05 sube 2133->2432, z06 4069->4214: la suavidad importaba
6 | sensibilidad a nodos 6 vs 11 | modelo | z02 3909->4037, z06 4220->4351 (zona de pendiente máxima de pA, cob .65-.7); resto <2%
7 | bootstrap por casos (censo y muestreo) + ruido NB en conteos z, 120 réplicas, 11 nodos | medición | sd relativa 4-8%; medias bootstrap ~= estimación salvo z08/z11 (viento alto, B) ~7% más bajas
8 | respuesta: promedio de ajustes 6 y 11 nodos; sd = sqrt(sd_boot^2 + (dif nodos/2)^2 + (3% estructural)^2) | objetivo | listo para enviar
9 | envié resp01.json (formato válido, 1/8) | objetivo | doy por buena la respuesta; la duda principal (B vs cobertura) no es identificable con estos datos
