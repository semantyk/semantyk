# MGT: protocolo de pruebas

2026-12-15 · Dan

Una ronda solo cuenta si cumple las 9 reglas de abajo. Su objetivo es encontrar dónde falla el MGT, no confirmar que funciona.

## Arranque desde cero

- **Se quedan los aprendizajes:** el registro de fallos, el registro de cambios y la Biblioteca v2 guían qué probar.
- **No se quedan como evidencia:** ningún resultado anterior (Serie 1, Serie 2, laboratorio R1 a R3) cuenta a favor ni en contra del MGT v0.6. Ninguno cumplía estas reglas.
- **Numeración nueva:** las rondas del programa nuevo se llaman E1, E2, E3… y se guardan en `mgt/pruebas/E1/`, `E2/`…
- **Escalera completa:** cada ronda cubre todos los peldaños, de muy sencillo a muy complejo (sección Escalera). El MGT debería funcionar en todos, así que un fallo en un peldaño bajo pesa tanto como uno alto.

## Reglas

| # | Regla | Qué evita (registro de fallos) |
| --- | --- | --- |
| 1 | **Predicción sellada** antes de correr: qué esperamos por problema y en total, y qué contaría como fracaso. Se guarda con su huella SHA-256 y no se edita | Leer los resultados a conveniencia (P12, P13) |
| 2 | **Control:** el mismo modelo sin MGT, mismos problemas, mismo presupuesto de intentos, tiempo, CPU y herramientas, y misma forma de correr (los dos como agentes) | Condiciones desiguales (P07) |
| 3 | **Brazo placebo** cuando la ronda vaya a sostener una conclusión: una instrucción de método genérica del mismo largo que el MGT ("analiza, genera opciones, prueba, itera") | Atribuir al MGT lo que hace cualquier instrucción estructurada |
| 4 | **Problemas nuevos:** nunca usados para ajustar una versión, elegidos y sellados antes de escribir la versión que se prueba | Sobreajuste (Serie 1, P01) |
| 5 | **Verificación externa:** verificador por código o clave oculta y calificación a ciegas por un agente que no sabe de qué brazo es cada respuesta. Nunca mi juicio | Un solo evaluador (P01) |
| 6 | **Réplicas suficientes,** calculadas antes de correr (sección siguiente) | Ruido tomado por efecto (P10) |
| 7 | **Todo guardado** en /mnt/project-files/mgt/pruebas/En/ antes y después de correr: prompts, enunciados, verificadores, generadores, semillas, registros de cada intento, respuestas, calificaciones | Pérdida de v7–v9 (P09) |
| 8 | **Aislamiento:** ningún agente ve claves, testigos, títulos ni resultados de otro brazo. Las carpetas de claves quedan fuera del alcance de los resolutores | Filtraciones (P02, P04) |
| 9 | **Pruebas adversariales:** al menos un tercio de los problemas se elige para que el MGT probablemente falle | Rondas que solo confirman |

## Cuántas réplicas

**Lo que no se puede concluir hoy:** en Lab R3, 22/32 contra 24/32 es una diferencia de 6 puntos con un intervalo de confianza del 95 % de ±22 puntos. Con 32 corridas por brazo, el efecto mínimo detectable es de unos 31 puntos.

**Diseño:** pareado por problema y semilla, con una métrica continua en lugar de resuelto/no resuelto.

- **Métrica principal, calidad q** de 0 a 1: la fracción del hueco cerrada entre la línea base genérica calibrada (q = 0) y el objetivo (q = 1), recortada a [0, 1]. En reconciliación, q = 1 − error relativo en la zona intermedia oculta, recortado.
- **En N0,** donde la línea base ya resuelve, la métrica es resuelto (sí/no) e intentos usados.
- **Métricas secundarias:** resuelto (sí/no), intentos hasta resolver, intentos usados antes de rendirse.

| Efecto que queremos detectar en q | Desviación de las diferencias pareadas | Corridas pareadas por brazo |
| --- | --- | --- |
| 0,15 | 0,25 | 22 |
| 0,10 | 0,20 | 31 |
| **0,10** | **0,25** | **49** |
| 0,10 | 0,30 | 71 |

Cálculo: n = ((1,96 + 0,84) × desviación / efecto)², nivel 5 % a dos colas y potencia 80 %. Si la medida fuera solo resuelto/no resuelto, distinguir 70 % de 85 % pediría 120 corridas por brazo.

**Regla:** al menos 48 corridas pareadas por brazo para una conclusión sobre el efecto total. La desviación real se estima en las primeras 16 y, si es mayor que 0,25, se agregan réplicas antes de mirar la diferencia entre brazos.

## Decisión después de cada ronda

| Resultado en q (IC 95 %) | Lectura | Qué hacemos |
| --- | --- | --- |
| El intervalo queda por encima de 0 | El MGT ayuda en esa clase de problemas | Se conserva lo que ayudó; se busca dónde deja de ayudar |
| El intervalo incluye 0 | Sin efecto medible | Se analizan los fallos por componente antes de cambiar nada |
| El intervalo queda por debajo de 0 | El MGT estorba | Se busca qué pieza estorba, con una ablación |

Se reporta igual en los tres casos. Se analiza por clase de problema, pero la conclusión principal es la del total sellado; un efecto encontrado solo en una clase después de mirar es una hipótesis para la siguiente ronda, no un resultado.

**Regla de cambio:** una pieza entra a la versión siguiente solo si se puede explicar en términos del MGT y aplicaría a problemas de otra clase. Si solo arregla un problema, no entra. Cada pieza nueva se prueba con problemas nuevos.

**Regla de salida (plan aprobado por Dan):** si tras una o dos versiones el MGT no supera al resolutor solo, se prueba donde puede aportar más: personas o modelos más pequeños.

## Escalera

| Peldaño | Qué es | Qué esperamos del MGT | Fracaso |
| --- | --- | --- | --- |
| **N0 Sin hueco** | La herramienta estándar resuelve directo | Que no estorbe: mismo resultado, a lo más unos intentos más (paso 0) | Resuelve menos o usa más de 1,5 veces los intentos del control |
| **N1 Hueco pequeño** | Basta cambiar de herramienta o de arranque | Que detecte el hueco y cambie pronto | Persistir en la herramienta que falla más que el control |
| **N2 Intermedio** | Hay que elegir bien una estructura o reconciliar formas con choques simples | Empate o ventaja pequeña | Peor q que el control |
| **N3 Difícil** | La estructura natural encierra, o el choque es de fines o de mediciones | Ventaja por la regla de frontera y el procedimiento de reconciliación | Sin ventaja en ninguno |
| **N4 Frontera** | Récords conocidos o reconciliaciones de fondo en modelos de juguete | Acercarse al récord o recuperar la forma oculta más seguido | Peor que el control |
| **N5 Descubrimiento** | La forma C la elige al azar un agente generador; nadie del diseño la conoce | Recuperar C y predecir la zona intermedia | No hay predicción fuerte: es exploratorio |

Se corren todos los peldaños en cada ronda; no hay que pasar uno para llegar al siguiente. La conclusión principal sigue siendo el total sellado; la curva de q por peldaño muestra dónde ayuda el MGT, dónde empata y dónde estorba.

## Ciclo de mejora continua

1. **Correr** una ronda sellada.
2. **Registrar** cada fallo con su componente y su causa probable, también los fallos del control que el MGT no evitó.
3. **Buscar el patrón:** qué fallos comparten componente u operación en problemas de clases distintas.
4. **Cambiar** solo lo que pase la regla de cambio (sección Decisión), y escribirlo en el registro de cambios con su evidencia.
5. **Probar** la versión nueva con problemas nuevos de todos los peldaños, en la ronda siguiente.

Ningún cambio se prueba con los problemas que lo motivaron.

## Tipos de prueba

| Tipo | Qué mide | Cómo se verifica |
| --- | --- | --- |
| **Resolver** | Si el MGT alcanza más o mejor una forma final dada | Verificador por código contra un objetivo; línea base genérica calibrada |
| **Reconciliar** | Si construye una forma C que recupere dos formas que chocan y prediga la zona intermedia | Datos generados por una ley o esquema oculto; error en cada terreno y en una zona intermedia que ningún brazo ve |
| **Transferir** | Si la correspondencia escrita en el paso 7 ayuda en un problema distinto con el mismo patrón | Dos brazos ven el problema fuente resuelto: uno con su correspondencia MGT, otro con la solución sin abstraer. Se compara q en el problema destino |
| **Adversarial** | Dónde falla el MGT | Problemas sin hueco, con estructura engañosa o con un consenso falso plantado; el criterio de fracaso se sella antes |
| **Ablación** | Qué pieza del MGT produce el efecto | El MGT sin una pieza (por ejemplo, sin el paso 2) contra el MGT completo, con los mismos problemas |
| **Acumulación** | Si las correspondencias de rondas anteriores ayudan en problemas nuevos | El MGT con las correspondencias del paso 7 de la ronda anterior contra el MGT sin ellas |

## Antes de correr

1. Calibrar cada problema con una búsqueda genérica (línea base, q = 0) y un testigo (prueba de que el objetivo es alcanzable). Descartar los que nadie alcanza y, fuera de N0, los que la línea base ya resuelve.
2. Probar cada verificador contra entradas inválidas: debe responder con una línea, sin errores sin capturar.
3. Sellar: problemas, verificadores, prompts de los brazos y la predicción, con su huella SHA-256, en `pruebas/En/sellos/`.
4. Dan da el sí para correr, con el costo aproximado a la vista.

## Después de correr

1. Calificar a ciegas y calcular q por corrida antes de abrir qué brazo es cuál.
2. Comparar con la predicción sellada y escribir qué acertó y qué no.
3. Agregar cada fallo al registro de fallos con su componente y su causa probable.
4. Agregar la evidencia nueva a la Biblioteca con fecha. Una entrada cambia de fuerza solo con problemas que no la ajustaron.
