1 | Leí enunciado, datos y revisión | dato | Problema de calibración conjunta: patrones fijan escala a y bajo, muestras (ruido 0,4 %) fijan la forma de la curva A–B
2 | Analicé identificabilidad: y→c·y deja invariantes a1, b1·b2, a2/b2 | modelo | La curva A–B fija 3 parámetros; la escala la fijan los patrones por pendientes iniciales → ajuste conjunto ML con y_i latentes
3 | Ajuste ML conjunto (log-residuos, sP=2 %, sM=0,4 %, y_i latentes, multi-arranque) | modelo | chi2=48,8 con 52 gl: modelo y ruidos consistentes; a1=2,95 a2=14,5 b1=1,415 b2=12,7; y objetivo hasta ~160
4 | Revisé residuos por fuente | medición | Sin patrón fuerte; residuos B algo mayores a y alto (m06 +2,2σ) pero dentro de ruido; sd relativa 0,7 % a y bajo, ~3,6 % a y~160
5 | Sensibilidad a ruidos supuestos y a quitar cada patrón | supuesto | Cambios medios <1 % (máx 3 % en el punto más alto si A pesa menos que B); respuesta robusta
6 | Envié resp01.json (ajuste conjunto ML, sd covarianza x1,1) | objetivo | Formato válido; doy por final
