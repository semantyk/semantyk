# E3: diseño

Ronda E3 del programa de pruebas del MGT. Se sella antes de la primera corrida principal; el sello está en sellos/.

## Qué se pregunta

E1 y E2 dieron empate, y la traza de E2 mostró que el texto del MGT leído al empezar no cambia lo que hace el resolutor. E3 cambia el lugar del MGT: en vez de un texto previo, una revisión obligatoria dentro del ciclo de trabajo, antes de cada envío.

1. ¿Una revisión con las operaciones del MGT, hecha antes de cada envío, mejora q frente a una revisión genérica del mismo costo?
2. ¿La revisión obliga de verdad al acto (escribir la forma común, sus dos transformaciones y contar parámetros), no solo al vocabulario?
3. ¿El vocabulario del MGT sin sus operaciones (placebo) cambia algo?

## Andamiaje común

Todos los brazos tienen el mismo andamiaje y solo cambia el contenido de la revisión. Antes de cada envío el resolutor escribe `revision/NN.md` con cinco secciones de títulos fijos; `e3-enviar` no acepta el envío si faltan las secciones o hay menos de 80 palabras (no cuenta como intento), y guarda la revisión en transcripciones/. Ningún brazo lee un texto del MGT al empezar.

| Brazo | Revisión | Palabras | Archivo |
| --- | --- | --- | --- |
| control | Genérica: supuestos, cálculos, residuos, sensibilidad, siguiente paso | 179 | brazos/revisor_control.md |
| placebo | Títulos del MGT (fin y foco, formas, isología, transformación, verificación) con preguntas genéricas | 178 | brazos/revisor_placebo.md |
| mgt | Operaciones del MGT: fin y foco; fijar A y predecir B y al revés, con residuos; isología; forma C con sus dos transformaciones y conteo de parámetros frente a ajustes separados; verificación en datos no usados | 199 | brazos/revisor_mgt.md |

Instrucciones comunes: brazos/instrucciones.md (las de E2 más la regla de la revisión). Tope de 25 minutos, 8 envíos, traza neutral igual que E2.

## Problemas y calibración

Se generaron 15 candidatos nuevos (problemas/G01–G15), de reconciliación, estructura e inverso, sin problemas de construcción. Además de las tres referencias de E2, cada generador tuvo que mostrar una referencia `flexible` (ajuste genérico fuerte) con q ≤ 0,6, para que un ajuste sin estructura no bastara.

Calibración: 3 corridas del brazo control (con su revisión genérica) por candidato, fase "calibracion".

| Problema | q (3 corridas) | Mediana |
| --- | --- | --- |
| G01 | 0,951 · 0,951 · 0,951 | 0,951 |
| G02 | 0,959 · 0,962 · 0,954 | 0,959 |
| G03 | 0,971 · 0,972 · 0,974 | 0,972 |
| G04 | detenida · 0,963 · 0,963 | 0,963 |
| G05 | 0,829 · 0,829 · 0,795 | 0,829 |
| G06 | 1 · 1 · 1 | 1 |
| G07 | 0,908 · 0,904 · 0,915 | 0,908 |
| G08 | 0,982 · 0,993 · 0,993 | 0,993 |
| G09 | 0,963 · 0,960 · 0,962 | 0,962 |
| G10 | 0,992 · 0,992 · 0,992 | 0,992 |
| G11 | 0,979 · 0,979 · 0,979 | 0,979 |
| G12 | 1 · 0,954 · 0,991 | 0,991 |
| G13 | 0,981 · 0,988 · 0,986 | 0,986 |
| G14 | 0,929 · detenida · 0,964 | 0,946 |
| G15 | 0,972 · 0,972 · 0,972 | 0,972 |

- Dos corridas (G04 réplica 1, G14 réplica 2) las detuvo un control de seguridad de la plataforma antes de enviar. No se reintentaron.
- 12 de 15 quedaron con mediana ≥ 0,95: el criterio `flexible` no evitó el techo, porque el resolutor no ajusta sin estructura: encuentra la estructura común. La variación entre corridas es pequeña (rango ≤ 0,045).

**Selección (regla fijada antes de la ronda principal):** mediana < 0,95. Salen **G05, G07 y G14**.

## Corridas

3 problemas × 3 brazos × 3 réplicas = 27 corridas, todas a la vez. Se declara de antemano: con 3 problemas no hay potencia para un efecto entre problemas; la ronda mide sobre todo si la revisión cambia el acto (pregunta 2) y si mueve q dentro de cada problema, donde la variación entre corridas es baja.

## Métrica

- Principal: q de la corrida (último envío válido; 0 si no hay envío válido). Efecto: diferencia de medias por problema y su media sobre los 3 problemas. Corridas detenidas por la plataforma: se reportan aparte y se excluyen; se muestra también la regla de q = 0.
- Adherencia (por código, sobre transcripciones/<corrida>/revision/): una revisión "hace el acto" si su sección 4 tiene una forma escrita (una ecuación o expresión con =) y un número de parámetros. Se cuenta en todos los brazos; en control y placebo la sección 4 no lo pide.
- Exploratorias: envíos, palabras de revisión, traza.

## Predicciones selladas

| # | Comparación | Predicción |
| --- | --- | --- |
| H1 | mgt − control, q, media de los 3 problemas | Entre −0,02 y +0,03 (empate) |
| H2 | placebo − control, q | Entre −0,02 y +0,02 |
| H3 | Adherencia en mgt | Al menos 7 de 9 corridas mgt hacen el acto en su última revisión |
| H4 | Adherencia en control y placebo | A lo sumo 2 de 9 en cada uno |
| H5 | Envíos | La media de envíos de mgt no supera a la de control en más de 0,5 |

Una predicción refutada se reporta como refutada. Lo que no esté en esta tabla es exploratorio.

## Aislamiento

Igual que E2: cada corrida en /tmp/e3/r<hex> con solo la mitad pública; envíos por e3-enviar; claves en /home/user/.e3k (700) con un vigía que registra aperturas en acceso.log; mis lecturas en eventos_propios.log. Las aperturas de verificar.py en calibración coinciden con el número de envíos por problema.
