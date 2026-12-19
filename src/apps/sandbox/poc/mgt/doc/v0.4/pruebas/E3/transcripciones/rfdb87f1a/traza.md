1 | Leí instrucciones, enunciado y datos | dato | A parece depender de cobertura, B de viento; censo calibra nivel absoluto
2 | Pendiente intra-sitio de log A vs viento ≈0; log B vs viento ≈ -1.85 w^2 | medición | A depende solo de cobertura (fija), B de viento; supuesto B no depende de cobertura
3 | Ajuste conjunto log-polinomio cúbico (sitios N libres + censo fijo) | modelo | pA cae de ~0.55 a ~0.06 con cobertura; pB de ~0.36 a ~0.06 con viento; cúbico hace joroba espuria en c bajo -> probar logística
4 | Logística simple rmse A .096 B .125, logística cuadrática .079/.076, log-cúbico .064/.061 | modelo | la forma de la curva importa; probar log-cuadrático y términos cruzados
5 | Log-cuadrático A en c y B en w^2: rmse .073/.072; cúbico .064/.061; término c en B ≈0.15±0.12 (no significativo); A no depende de viento (0.02±0.03) | modelo | separación A~c, B~w confirmada; falta forma exacta de pA(c)
6 | pA empírico por sitio (N de B o censo) vs cobertura | medición | sigmoide clara: meseta ~0.58 (c<0.3), caída en c~0.55, piso ~0.07-0.09 en c>0.85; ajustar sigmoide 4 parámetros
7 | Sigmoide 4p en A (meseta .58, piso .07, c0=.557, k=9.9) + B log-cuadrático en w: rmse .046/.047; estimaciones estables entre formas de B | modelo | modelo final candidato; validar con censo excluido
8 | Exclusión de censo (C01,C04,C07,C05+C09,C02+C06+C10): error de N desde A -3.4%..+7.4%, desde B -2.7%..+3.5% | medición | calibración absoluta robusta; falta validar extrapolación a cobertura/viento altos
9 | Término de cobertura en B: 0.021±0.078; LOO en muestreo predice A desde B: sesgo 0.000, sd 0.047 (c>0.6: 0.002, sd 0.057, n=16) | medición | extrapolación a cobertura alta validada; supuesto B indep. de cobertura compatible
10 | Regeneré JSON con ajuste completo (el anterior venía de un ajuste con censo excluido) | otro | respuesta = modelo sigmoide-A + w^2-B con todos los datos
11 | Escribí revision/01.md y envié resp01.json | objetivo | primer envío con el modelo final
12 | Envío 1/8 aceptado con formato válido | objetivo | no hay más mejoras justificadas; cierro
