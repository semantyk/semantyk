1 | leí instrucciones, enunciado, datos | dato | A parece depender de cobertura, B de viento; censo solo en cobertura baja/viento bajo -> riesgo de extrapolación
2 | calculé pA=A/N y pB=B/N en censo | medición | pA~0.56 leve baja con cobertura, sin viento claro; pB~0.35 baja con viento
3 | regresión censo y pendiente intra-sitio de viento | medición | pendiente viento B en censo -0.53 vs -1.8 intra-sitio en M: efecto de viento no lineal (mayor a viento alto); A sin efecto de viento
4 | log(A/B) ajustado por sitio vs cobertura y lA medio vs cobertura | medición | caída tipo umbral de A con cobertura >0.4; lA medio cae igual que el cociente -> B no depende de cobertura (supuesto: N indep. de cobertura)
5 | modelo conjunto: logN latente por sitio (censo fijo), fA(cobertura) y fB(viento) lineales a trozos, var=1/mu+s2 | modelo | ajuste bueno (residuos sd~0.045 en todos los grupos); logN de M no depende de cobertura (pend 0.07) -> consistente con B sin efecto de cobertura
6 | comparé 6 vs 11 nudos | sensibilidad | cambios <4% (z06, z02 los más sensibles: cobertura alta-intermedia)
7 | promedié 5/6/8/9/11 nudos (usé 6,8,9,11); sd = sd modelo + dispersión entre nudos + 3% estructural | objetivo | respuesta lista para envío 01
8 | envié resp01.json (válido 1/8) | objetivo | doy por cerrada la respuesta
