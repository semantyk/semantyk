1 | leí enunciado, datos y revision.md | dato | modelo A->B->C de primer orden, C simétrico en k1,k2; absorbancia debe romper la simetría
2 | ajuste conjunto A->B->C con 5 parámetros, multistart | modelo | dos mínimos con chi2 idéntico 42.1 (k1,k2 intercambiados): degeneración exacta porque absorbancia = base + c1 e^-k1t + c2 e^-k2t con eA,eB libres
3 | rompo degeneración por signo de eB (absortividad >= 0) | supuesto | solución física k1=0.061, k2=0.0202, eB=0.78>0; la otra exige eB=-0.18, imposible
4 | covarianza (Jacobiano) + 20000 muestras de parámetros para sd de B | medición | sd relativas 0.5-4 %; chi2=42.1/47 dof, ajuste consistente con ruido declarado
5 | ajuste solo con técnica 2 | dato | k=(0.0610,0.0202) igual al conjunto pero sin decir cuál es k1: C es simétrico
6 | prueba eB=0 | modelo | chi2 sube a 404: B sí absorbe; descarta modelo sin B
7 | rama alternativa (k1 lento) | sensibilidad | B pico 0.21 vs 0.64: la decisión de signo de eB cambia B ~3x; es la decisión clave
8 | inflo sd x2 por error de modelo y escribo respuesta | objetivo | listo para enviar
9 | envío 1 válido (resp01.json) | objetivo | doy por terminada la tarea
