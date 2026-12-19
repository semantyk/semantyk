# E6: diseño

Estado: propuesto, sin correr. Prueba la hipótesis de Dan de que el 0 se parece al foco y el ∞ al fin (modelo/preguntas.md, Q1, cuarta parte).

## Qué se pregunta

Si el 0 es como el foco y el ∞ como el fin, invertir (x ↦ 1/x, que intercambia 0 e ∞) debería intercambiar foco y fin.

## El riesgo de circularidad

Poner el origen en 0 suele ser una convención: el tiempo empieza en t = 0 porque así se elige. Contar esos casos confirmaría la hipótesis sin probar nada. Además, cambiar la variable por 1/x solo cambia las etiquetas: el mismo régimen pasa de llamarse 0 a llamarse ∞.

Por eso la prueba usa solo **dualidades por inversión**: dos descripciones del mismo fenómeno, una con variable x y otra con 1/x, cada una con su propio punto de partida. La pregunta deja de ser de etiquetas: ¿el régimen del que parte una descripción es el régimen al que quiere llegar la otra?

## Casos

Regla de selección, fijada antes de codificar: toda dualidad documentada en física o matemáticas de la forma x ↦ c/x entre dos descripciones del mismo fenómeno, hallada con una búsqueda declarada de antemano. Se excluyen las que no tengan fuente que diga de qué régimen parte cada descripción.

Candidatos ya identificados, por verificar:

| Caso | Variable | Qué relaciona |
| --- | --- | --- |
| Kramers y Wannier (1941) | Temperatura | El Ising a baja temperatura con otro a alta temperatura |
| Montonen y Olive (1977), dualidad S | Acoplamiento | Una teoría con acoplamiento fuerte con otra con acoplamiento débil |
| Dualidad T | Radio | Una cuerda en un radio R con otra en un radio inverso |
| Circuitos | Resistencia y conductancia | Un circuito con su dual |

**Control:** dualidades por x ↦ −x (carga, paridad, inversión del tiempo). La hipótesis predice que ahí foco y fin no se intercambian.

## Cómo se codifica

- **Definiciones fijas:** foco es el régimen del que parte el trabajo histórico de cada descripción (el que se sabía calcular o se tomaba como dado). Fin es el régimen al que ese trabajo quería llegar.
- **Codificadores ciegos:** dos sesiones independientes leen las fuentes de cada caso y marcan foco y fin de cada descripción, sin conocer la hipótesis ni el resto de los casos.
- **Desacuerdos:** cuentan como caso no codificable, no se resuelven a favor de nadie.

## Qué contaría como éxito o fracaso

- **Se sostiene** si en casi todos los casos por inversión el foco de una descripción es el fin de la otra, y en el control no.
- **Se cae** si el intercambio ocurre por igual en los dos grupos, o si en los casos por inversión no ocurre.
- **Límite:** con pocos casos (unos 6 a 10) la prueba es exploratoria. Con 10 casos, haría falta un intercambio en al menos 9 para que no se explique por azar. Si no se alcanza, el resultado se reporta como no concluyente, no como apoyo.

## Lo que no prueba

Aunque se sostenga, mostraría que la inversión intercambia los puntos de partida y de llegada en estas dualidades. No mostraría que el 0 *es* el foco: eso sería agregar una propiedad al sistema.
