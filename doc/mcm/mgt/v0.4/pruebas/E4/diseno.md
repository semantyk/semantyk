# E4: diseño

Réplica de E3 con más problemas bajo el techo, la prueba estadística sellada y una ablación de la sección 4 del revisor. Se sella antes de cualquier calibración; el sello está en sellos/.

## Qué se pregunta

1. ¿La revisión del MGT en el ciclo mejora q frente a una revisión genérica del mismo costo, con 10 a 12 problemas bajo el techo? (E3: +0,019 con 3 problemas.)
2. ¿La ganancia, si la hay, viene de la sección 4 (forma común, sus transformaciones y el conteo de parámetros)?
3. ¿Se repite que el vocabulario sin las operaciones (placebo) no hace nada?

## Brazos

Mismo andamiaje que E3: revisión obligatoria `revision/NN.md` antes de cada envío, cinco secciones de títulos fijos, al menos 80 palabras; `e4-enviar` rechaza el envío sin ella.

| Brazo | Revisión | Palabras |
| --- | --- | --- |
| control | Genérica (la de E3) | 179 |
| placebo | Títulos del MGT con preguntas genéricas (la de E3) | 178 |
| mgt | Operaciones del MGT (la de E3) | 199 |
| mgt_sin4 | La de mgt con la sección 4 cambiada por la sección 4 del control (Sensibilidad) | 184 |

Cambio de protocolo respecto a E3, igual en todos los brazos (P30): cada corrida tiene `/tmp/e4/<corrida>/tmp` para temporales, y las instrucciones prohíben crear archivos en /tmp fuera de su carpeta.

## Problemas

16 candidatos nuevos (problemas/H01–H16), hechos por 8 generadores con la interfaz de E4 (run/interfaz.md): las familias que quedaron en techo en E3 están descartadas; se buscan los rasgos de los tres problemas de E3 que quedaron bajo el techo (agregación de unidades heterogéneas por una respuesta no lineal, dos procesos de medición con selección distinta, estructura a partir de registros con confusión); y hay una referencia nueva, `casi` (la forma correcta con un mecanismo omitido), que debe quedar entre 0,5 y 0,85. Los 16 cumplieron las cinco referencias según sus generadores.

## Calibración y selección

- 3 corridas del brazo control por candidato, fase "calibracion".
- Se eligen los candidatos con mediana de q < 0,95. Si son más de 12, se toman los 12 de mediana más baja. Si son menos de 8, no se corre la ronda principal y se informa.
- Las corridas detenidas por la plataforma (control de seguridad o límite de uso) no cuentan; la mediana se toma de las que terminaron, con al menos 2.

## Ronda principal

Elegidos × 4 brazos × 3 réplicas (de 96 a 144 corridas). Tope de 25 minutos y 8 envíos por corrida, como en E3.

## Métrica y prueba sellada

- q de la corrida (último envío válido). Corridas detenidas por la plataforma: se excluyen y se reportan aparte; también se muestra la regla de q = 0.
- Efecto: diferencia de medias por problema, promediada sobre problemas.
- **Prueba sellada:** permutación de brazos dentro de cada problema, 20 000 permutaciones, semilla 4, una cola (mgt > control), α = 0,05. Mismo procedimiento para mgt − mgt_sin4 y placebo − control (dos colas).
- Adherencia (por código, igual que E3): la última revisión hace el acto si su sección 4 tiene una expresión con "=" y un número de parámetros.

## Predicciones selladas

| # | Comparación | Predicción |
| --- | --- | --- |
| H1 | mgt − control, q | Entre +0,005 y +0,04, con p < 0,05 en la prueba sellada |
| H2 | mgt − mgt_sin4, q | Mayor que 0; al menos la mitad de la ventaja de mgt sobre control |
| H3 | placebo − control, q | Entre −0,02 y +0,02, p ≥ 0,05 |
| H4 | Adherencia | mgt ≥ 80 % de las corridas; control, placebo y mgt_sin4 ≤ 20 % cada uno |
| H5 | Envíos | Media de mgt no más de 0,5 sobre control |

Una predicción refutada se reporta como refutada. Lo que no está en esta tabla es exploratorio.

## Aislamiento

Igual que E3: carpeta propia por corrida con solo la mitad pública; envíos por e4-enviar; claves en /home/user/.e4k (700) con un vigía que registra aperturas en acceso.log; mis lecturas en eventos_propios.log.
