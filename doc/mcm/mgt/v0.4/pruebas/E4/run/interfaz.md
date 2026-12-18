# Interfaz de un problema de E4

Un problema tiene id `Gxx` y dos mitades separadas:

- **Pública**, en `/mnt/project-files/mgt/pruebas/E4/problemas/Gxx/`:
  - `meta.json`: `{"id":"Gxx","familia":"<texto corto>","clase":"reconciliacion"|"construccion"|"inverso"|"estructura","adversarial":true|false,"tipo":"oculto"|"resolver","presupuesto":8,"seleccion":"ultima"|"mejor"}`
  - `publico/enunciado.md` y los datos que verá el resolutor. Nada de la clave, ni pistas de la familia oculta.
- **Clave**, en `/home/user/.e4k/problemas/Gxx/clave/` (nunca en la carpeta del proyecto):
  - `generar.py`: genera todo desde `semilla.txt`; reescribe `publico/` y la clave.
  - `parametros.json`, `semilla.txt`, y la verdad oculta (por ejemplo `zona_real.csv`).
  - `verificar.py`: `calificar(ruta_respuesta) -> dict` con `q` (float en [0,1]), `valido`, `resuelto` (q ≥ 0,95), `retro` (texto de una línea que ve el resolutor), `valor` (la cifra principal, por ejemplo el error), `detalle` (dict). Nunca lanza excepciones; tarda menos de 10 s; solo usa la biblioteca estándar, numpy y scipy; lee su clave con rutas relativas a `__file__`.
  - `calibrar.py`: imprime una tabla con el q de cada referencia (ver abajo) y prueba 3 entradas inválidas.

## Métrica

- **q continua, sin piso.** Nada de "0 si el error pasa de X". Para predicciones: q = exp(−ē/s), con ē el error que corresponda (relativo medio, por ejemplo) y s fijada para que la referencia ingenua quede entre 0,15 y 0,40.
- **Problemas de predicción:** la respuesta es JSON `{"y": {...}, "sd": {...}, "nota": "<hasta 600 caracteres>"}`; `sd` es la incertidumbre (desviación estándar) de cada predicción. El verificador calcula además el CRPS gaussiano medio normalizado y lo pone en `detalle.crps` (no entra en q).
- **Construcción u optimización:** q = (v − v_base)/(v_testigo − v_base) recortado a [0,1], con v_testigo de una búsqueda larga y fuerte, para que q = 1 sea difícil.
- **Estructura (correspondencias, entidades, grafos):** q basada en F1 u otra medida continua.

## Referencias obligatorias en calibrar.py

| Referencia | Qué es | Debe dar |
| --- | --- | --- |
| testigo | Usa la familia o el mecanismo verdadero | q ≥ 0,9 |
| identificable | Un enfoque con principios que solo use lo público, sin conocer la familia oculta | q ≥ 0,6. Si no se alcanza, la trampa no es identificable y el problema no sirve |
| ingenua | Lo primero que haría alguien con prisa (un ajuste genérico, una sola fuente, el algoritmo estándar) | q entre 0,1 y 0,45 |

## Reglas de diseño

- Datos sintéticos, parámetros nuevos sacados de la semilla. Nada que tenga solución publicada o récord conocido.
- La dificultad debe venir de reconciliar o construir, no de adivinar formato. El enunciado dice exactamente qué entregar.
- Si es adversarial, la trampa debe poder detectarse con lo público (por eso la referencia identificable).
- Ningún cálculo del resolutor debería necesitar más de 3 minutos.

## Novedades de E3 (siguen vigentes en E4)

- **Dificultad objetivo:** en E2, 13 de 23 candidatos quedaron en techo con el modelo solo. En E3 el objetivo es que un resolutor muy fuerte, sin método, quede entre q 0,4 y 0,85. Para eso: la trampa o el desacuerdo entre fuentes no se resuelve con un ajuste flexible; hay que encontrar la estructura que genera ambas fuentes. Un ajuste genérico muy bueno (redes, splines, mezcla de modelos) debe quedarse en q ≤ 0,6.
- **Referencia nueva obligatoria en calibrar.py:** `flexible`, un ajuste genérico fuerte que solo use lo público (por ejemplo, gradient boosting o un spline por fuente con corrección de sesgo). Debe dar q ≤ 0,6. Si da más, el problema no separa estructura de ajuste y hay que rediseñarlo.
- **Construcción:** no se usan (el testigo quedó por debajo del modelo en E2).
- **Temas neutros:** física, química, ingeniería, ecología o logística de juguete. Nada de medicina, seguridad informática, armas, patógenos ni finanzas de personas.

## Novedades de E4

- **Lo que aprendimos en E3:** 12 de 15 problemas quedaron en techo (q ≥ 0,95) con un resolutor fuerte sin método, aunque la referencia `flexible` diera q ≤ 0,6. El resolutor no ajusta a ciegas: reconoce la estructura común cuando es una forma de libro (dos sensores con offset, laminar/turbulento, Darcy/Forchheimer, relojes con deriva, colapso de escala, corrección de extremo, censura y truncamiento). Esas familias quedan descartadas.
- **Los tres que quedaron bajo el techo** (q 0,81 a 0,93) compartían algo: (a) la discrepancia entre fuentes viene de agregar unidades heterogéneas a través de una respuesta no lineal, con la heterogeneidad no observada directamente; (b) dos procesos de medición con curvas de detección o selección distintas, que hay que modelar junto con la cantidad de interés; (c) estructura de dependencias inferida de registros con ruido y confusión. Usa esos rasgos como guía, con instancias y temas nuevos, no copias.
- **Para quedar bajo el techo:** la forma verdadera no debe ser una forma de libro reconocible por su nombre; debe haber al menos dos mecanismos de distorsión que interactúan (no uno solo que se corrige por separado); y la información que distingue la forma correcta de las casi correctas debe estar en una parte pequeña de los datos (un régimen, una subpoblación, unas pocas mediciones cruzadas), no en todo el conjunto.
- **Nueva referencia obligatoria:** `casi`, la forma correcta con uno de los dos mecanismos omitido o con la heterogeneidad reemplazada por su media. Debe dar q entre 0,5 y 0,85. Si da más de 0,85, el problema no premia encontrar la estructura completa y hay que rediseñarlo.
