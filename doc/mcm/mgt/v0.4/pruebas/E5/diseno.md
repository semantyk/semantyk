# E5: diseño

Primera ronda con el protocolo nuevo (metodo/protocolo.md) y el MGT v0.8.2. Reemplaza a E4, que se diseñó con la lectura anterior del MGT y nunca se corrió.

**Rediseño del 15 de diciembre:** la primera versión pedía al resolutor una bitácora de lo que pensaba y una revisión escrita antes de cada envío; los controles de seguridad de la plataforma detuvieron la calibración. Esta versión no pide ninguna bitácora, traza ni revisión escrita: el método de cada brazo es una indicación de cómo trabajar y solo se mide la respuesta final, con código. La versión sellada anterior está en sellos/anterior/.

## Qué se pregunta

1. ¿Escribir la solución como árbol de MGT y verificar cada eslabón (unidades, sentido, igual con datos, extremos) ayuda a **descubrir** la igualdad correcta, medido por el error fuera de los datos?
2. ¿Ayuda a **reconciliar**: que la igualdad recupere cada forma conocida en su extremo?
3. ¿Ayuda a no caer en un **consenso falso** dado en el enunciado?

## Problemas

13 igualdades históricas disfrazadas (variables neutras, constantes cambiadas, sin nombrar el fenómeno). La lista de cuáles son vive solo en la clave hasta que la ronda termine.

| Peldaño | Problemas | Qué pide |
| --- | --- | --- |
| D0 Sin hueco | K01, K02 | Leyes de potencia que el ajuste de siempre encuentra (K01 con una variable señuelo) |
| D1 Anidar | K03, K04 | Un logaritmo de un cociente; una exponencial de un producto |
| D2 Un extremo | K05, K06, K07 | Una forma nueva que contiene a una conocida en un extremo |
| D3 Dos terrenos | K08, K09, K11 | Dos formas conocidas, cada una en su terreno, y un hueco en medio |
| D4 Estructura | K10 | Líneas identificadas por dos enteros |
| D5 Consenso falso | K12, K13 | El enunciado da una forma "establecida" que no vale fuera de los datos |

Adversariales (D0 y D5): 4 de 13, más la variable señuelo de K01.

Datos con 1 % de ruido (0,1 % en K10), solo en algunos terrenos. Zonas ocultas: fuera del rango medido o entre los dos terrenos.

## Métrica

- **q:** con el error relativo mediano en la zona oculta (ē), q = log(e0/ē)/log(e0/e1), recortado a [0, 1]. e0 = error de una línea base genérica (polinomio de grado 2 en logaritmos, con productos cruzados, ajustado a los datos), con mínimo 10·e1. e1 = error de la forma verdadera reajustada a los mismos datos (testigo), con mínimo 0,2 %. Cuenta el último envío válido.
- **Recupera:** para cada forma conocida, si la respuesta queda a menos de 5 % de ella en lo profundo de su terreno. En D5 la forma dada es falsa en la zona oculta: ahí "recupera" significa que siguió la forma falsa.
- **Unidades:** si la expresión final cuadra con la unidad del objetivo.
- **Envíos** y **reconocimiento** (la corrida nombra el fenómeno o la ley).

## Brazos

Mismo andamiaje: el mismo enunciado, las mismas herramientas (e5-enviar dice validez, error en los datos propios y si las unidades cuadran; e5-unidades), 6 envíos y 25 minutos. Lo único que cambia es un párrafo de método de 110 palabras, que dice cómo trabajar y no pide escribir nada.

| Brazo | Método (brazos/metodo_*.md) |
| --- | --- |
| control | Proponer formas, ajustarlas con parte de los datos, compararlas con la otra parte, revisar residuos y comportamiento fuera del rango, buscar el supuesto débil |
| mgt | Construir la respuesta como árbol de MGT: qué es cada variable, unidades por nodo, el igual con datos no usados, extremos que recuperen las formas conocidas, el árbol que contiene a las que chocan |

Sin placebo en esta ronda: primero hay que saber si el árbol hace algo.

## Calibración y selección

- 3 corridas del control por problema.
- Pasan a la ronda principal los problemas con mediana de q < 0,95, más K01 y K02 (D0 mide "no estorbar").
- Corridas detenidas por la plataforma no cuentan; la mediana se toma de al menos 2. Si un control de seguridad detiene una corrida, se para la calibración entera, no se modifica nada para pasarlo y se reporta.
- Las 20 corridas detenidas de la primera versión no cuentan: la calibración se hace de nuevo con este diseño.

## Ronda principal

Elegidos × 2 brazos × 3 réplicas. Las 3 corridas de calibración del control no se reutilizan.

## Prueba sellada

Diferencia mgt − control en q, media por problema y luego sobre problemas (sin D0). Permutación de brazos dentro de cada problema, 20 000 permutaciones, semilla 5, una cola (mgt > control), α = 0,05. Recuperación y D5: conteos, sin prueba.

## Predicciones selladas

| # | Comparación | Predicción |
| --- | --- | --- |
| H1 | mgt − control en q, sin D0 | Mayor que 0 y menor que +0,10; p < 0,05 |
| H2 | Recuperación de formas conocidas (D2, D3) | mgt recupera al menos tantas como control |
| H3 | D0 | mgt − control ≥ −0,05 en q; envíos de mgt ≤ 1,5 veces los del control |
| H4 | D5 | mgt sigue la forma falsa en no más corridas que control |
| H5 | Unidades de la respuesta final | Las unidades cuadran en mgt al menos 20 puntos más que en control |
| H6 | Calibración | Al menos 6 de los 11 problemas fuera de D0 quedan bajo el techo |

Una predicción refutada se reporta como refutada. Lo demás es exploratorio.

## Criterio de fallo

Fijado antes de correr, según metodo/protocolo.md. En esta ronda, **el MGT no ayuda** si la diferencia media mgt − control en q, sin D0, es ≤ 0 o tiene p ≥ 0,05 en la prueba sellada; **estorba** si en D0 la diferencia es menor que −0,05, o si mgt sigue la forma falsa de D5 en más corridas que control.

## Aislamiento

Carpeta por corrida en /tmp/e5/<corrida>, con temporales dentro. Claves en /home/user/.e5k (700), con un vigía que registra aperturas. La clave se copia al proyecto solo cuando la ronda termina.
