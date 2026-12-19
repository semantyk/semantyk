# E3: informe

2026-12-15, 12:00–12:40 UTC. Diseño y predicciones selladas en diseno.md y sellos/principal.txt (12:26:16 UTC, antes de la primera corrida principal; SHA-256 del archivo de sellos 5d9598e6…f4ea38).

## En breve

1. **Hecho:** 15 problemas nuevos (G01–G15), calibrados con 3 corridas cada uno; 3 elegidos por la regla sellada (mediana < 0,95); 27 corridas principales (3 problemas × 3 brazos × 3 réplicas), calificadas por código.
2. **Qué cambió respecto a E2:** el MGT ya no es un texto leído al empezar. Es una revisión obligatoria antes de cada envío, con el mismo andamiaje y el mismo costo en los tres brazos. Solo cambia el contenido de la revisión.
3. **El acto sí cambió:** 9 de 9 corridas mgt escribieron una forma común y contaron parámetros; 1 de 9 en placebo y 0 de 9 en control. Es la primera vez en el programa que el MGT cambia lo que hace el resolutor (contrasta con F25 y F26 de E2).
4. **El resultado, chico y dentro del empate predicho:** mgt − control = **+0,019** en q (por problema −0,001, +0,011, +0,047). La predicción sellada H1 (entre −0,02 y +0,03) se cumple. Con 3 problemas no es evidencia de efecto.
5. **El placebo no hace nada:** placebo − control = −0,003. El vocabulario del MGT sin sus operaciones no cambia ni el acto ni q.
6. **El método de prueba volvió a fallar en el mismo lugar:** 12 de 15 problemas en techo con el modelo solo, aunque el generador tuvo que mostrar que un ajuste flexible fallaba.

## Diseño

Ver diseno.md. Lo esencial:

- Antes de cada envío, el resolutor escribe `revision/NN.md` con cinco secciones de títulos fijos y al menos 80 palabras. `e3-enviar` rechaza el envío si falta (no cuenta como intento) y guarda la revisión.
- control: revisión genérica (supuestos, cálculos, residuos, sensibilidad, siguiente paso), 179 palabras.
- placebo: títulos del MGT con preguntas genéricas, 178 palabras.
- mgt: operaciones del MGT, 199 palabras. Sección 2: fijar la forma A y predecir B, y al revés, con residuos. Sección 4: escribir la forma común C, sus dos transformaciones, y contar sus parámetros frente a los ajustes separados. Sección 5: verificar en datos no usados.
- Las revisiones midieron 300 a 440 palabras en los tres brazos: el costo fue parejo.

## Calibración

3 corridas del brazo control por candidato (tabla en diseno.md).

- 12 de 15 con mediana ≥ 0,95. La referencia `flexible` (q ≤ 0,6 obligatoria) no evitó el techo: el resolutor no ajusta a ciegas, encuentra la estructura común solo.
- La variación entre corridas fue baja (rango ≤ 0,05). El ruido de calibración de E2 (P25) no se repitió en estos problemas.
- El generador de G13 avisó que su problema podía quedar en techo, y quedó.
- 2 corridas detenidas por la plataforma (ver Aislamiento).

## Resultados principales

q por corrida (último envío válido; todas las corridas usaron un solo envío):

| Problema | control | placebo | mgt |
| --- | --- | --- | --- |
| G05 (laboratorio y estanques) | 0,819 · 0,829 · 0,829 | 0,829 · 0,810 · 0,813 | 0,829 · 0,829 · 0,816 |
| G07 (dos métodos de conteo) | 0,911 · 0,919 · 0,913 | 0,909 · 0,912 · 0,922 | 0,931 · 0,931 · 0,913 |
| G14 (grafo de dependencias) | 0,964 · 0,929 · 0,895 | detenida · 0,895 · 0,964 | 1,000 · 0,964 · 0,964 |

| Comparación | G05 | G07 | G14 | Media | p (permutación dentro de problema) |
| --- | --- | --- | --- | --- | --- |
| mgt − control | −0,001 | +0,011 | +0,047 | **+0,019** | 0,045 |
| mgt − placebo | +0,007 | +0,011 | +0,047 | +0,022 | 0,019 |
| placebo − control | −0,008 | 0,000 | −0,000 | −0,003 | 0,74 |

- **Los valores p no estaban sellados.** Los calculé después de ver los datos (20 000 permutaciones de brazo dentro de cada problema, semilla 4). Son exploratorios. Con 3 problemas no dicen nada sobre problemas nuevos, solo sobre estas corridas.
- Con la regla de q = 0 para la corrida detenida: mgt − control +0,019 y placebo − control −0,106. La diferencia del placebo es solo la corrida detenida.
- Sin las 4 corridas que compartieron carpetas de trabajo (ver Aislamiento): mgt − control +0,018, mgt − placebo +0,020, placebo − control −0,002. No cambia la lectura.

## Predicciones selladas contra lo observado

| # | Predicción | Observado | Veredicto |
| --- | --- | --- | --- |
| H1 | mgt − control entre −0,02 y +0,03 | +0,019 | Se cumple |
| H2 | placebo − control entre −0,02 y +0,02 | −0,003 | Se cumple |
| H3 | ≥ 7 de 9 corridas mgt hacen el acto | 9 de 9 | Se cumple |
| H4 | ≤ 2 de 9 en control y en placebo | 0 de 9 y 1 de 9 | Se cumple |
| H5 | Envíos mgt ≤ control + 0,5 | 1,0 y 1,0 | Se cumple |

H1 y H2 se cumplen porque predije empate. H3 y H4 sí dicen algo: la revisión en el ciclo obliga al acto, cosa que el texto previo de E2 no logró.

## Qué hizo la revisión (mecanismo)

- **G07:** dos de las tres corridas mgt modelaron la detección de cada método con curvas paramétricas cortas (una sigmoide de 4 parámetros para A y exp(b₀ − k·w²) para B). Su sección 4 contó 46 parámetros contra unos 84 de los ajustes separados. Las corridas control y placebo usaron splines por tramos (unos 11 nodos). Las dos corridas paramétricas llegaron a 0,931; las otras siete, a 0,909–0,922. Es lo que se espera si contar parámetros empuja a "generar en vez de ajustar".
- **G14:** la diferencia es de 1 a 3 aristas de 60. Es real pero pequeña.
- **G05:** todos los brazos quedaron en 0,81–0,83. Las revisiones de los tres brazos nombran el efecto de Jensen (la no linealidad que hace que el promedio en estanques no sea el del laboratorio) en 7 de 9 corridas. Reconocer el efecto no es lo que separa: el acto ocurrió en mgt y no movió q. No sé aún qué limita G05; falta comparar las formas enviadas con la clave.

## Aislamiento y defectos

- **Claves:** ninguna corrida leyó una clave. En cada problema, las aperturas de verificar.py son envíos + 1; las 15 aperturas extra son todas de las 12:26:17, mi cálculo de los sellos (registros/eventos_propios.log).
- **Escrituras fuera de la carpeta:** siete corridas escribieron borradores en /tmp/e3s, /tmp/e3w o /tmp/e3work, compartidos entre corridas. Solo un par puede haber filtrado entre corridas del mismo problema (calibración de G05 → r0ca6dad3, G05 control). Copié todo a registros/fuera_de_carpeta/ y borré los originales. El análisis sin esas corridas está arriba.
- **Controles de seguridad de la plataforma:** 3 corridas detenidas antes de enviar y no reintentadas: r958b1273 (calibración G04), r2a79c68d (calibración G14) y r2612c0de (principal G14, placebo). Ninguna la detuvo el resolutor ni el brazo.
- **Corrida de prueba de la maquinaria:** antes del vigía hice una corrida de prueba (G08) que leyó verificar.py una vez; la borré con su asignación y quedó en eventos_propios.log. G08 no entró a la ronda principal.

## Qué aprendimos del método

1. **El lugar importa más que el texto.** Con el mismo modelo, el texto previo (E1, E2) no cambió el acto; la revisión obligatoria lo cambió en 9 de 9. Para medir el MGT hay que ponerlo donde actúa.
2. **El techo es el cuello de botella del programa.** E1 16/18, E2 13/23, E3 12/15. La referencia `flexible` no lo resolvió. Los problemas sintéticos con una estructura que el generador conoce son, por construcción, problemas que el modelo resuelve.
3. **Tres problemas no alcanzan.** Con la varianza baja de E3, 10 a 12 problemas bajo el techo y 3 réplicas bastarían para ver un efecto de +0,02.
4. **La adherencia por código funciona.** Contar una ecuación y un número de parámetros en la sección 4 separó los brazos sin ambigüedad y sin un clasificador.
5. **El aislamiento por carpeta no impide escribir fuera.** Hace falta un /tmp propio por corrida.

Archivos: diseno.md, sellos/, corridas.jsonl, brazos/, problemas/Gxx/{publico, clave, meta.json}, registros/, transcripciones/<corrida>/{prompt.md, revision/, envios/, traza.md, trabajo/}, run/.
