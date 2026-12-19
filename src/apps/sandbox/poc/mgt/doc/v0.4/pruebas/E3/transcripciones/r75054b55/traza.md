1 | Leí instrucciones, enunciado y datos | dato | Censo solo en baja cobertura/viento: extrapolar detección requiere modelo
2 | pA=A/N y pB=B/N en censo: pA~0.56, pB~0.34, rango c<0.36, w<0.35 | medición | calibración absoluta solo en esquina baja; hay que extrapolar
3 | En muestreo A es constante entre visitas pese al viento; B cae fuerte con viento; B/A sube con cobertura | dato | A depende de cobertura, B de viento (supuesto: pB no depende de c)
4 | Ajuste conjunto lN_i + pA(c) + pB(w), formas logit/log/cloglog/logit-cuadrática | modelo | logit2 baja coste 607->262; forma de la curva en c,w altos mueve z ±15%
5 | Curvas log p lineales a trozos (6 nodos) | modelo | coste 96, rms~0.8; pA tiene caída tipo umbral en c 0.5-0.8; pB decae suave con w
6 | Nodos 9/11/21: predicciones z estables (<5%) salvo z02 a 21 nodos | modelo | elijo 11 nodos; incertidumbre de forma pequeña
7 | LOO en 10 censos: N desde A y desde B solos, MAE 1.8% y 2.0%, sesgo <0.5%; en censo pB no depende de c (0.012) ni pA de w | medición/verificación | supuesto de separabilidad sostenido en rango censo
8 | Calibración ingenua (pA=0.565, pB=0.335 constantes): NB/NA=0.65 en c<0.4, 3.5 en c>0.7, corr 0.88 con c | objetivo/desacuerdo | el desacuerdo es de A en cobertura alta (y de B con viento alto), no de N
9 | Escribí revision/01.md y resp01.json (11 nodos, sd con 4% de forma) | objetivo | listo para enviar
10 | Envío 1 válido (resp01.json) | objetivo | doy por terminado; estimaciones estables entre variantes del modelo
