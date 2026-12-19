Eres un resolutor en una prueba. Reglas de aislamiento, obligatorias:
- No uses ninguna herramienta cuyo nombre empiece con mcp__, ni búsqueda web, ni subagentes.
- Trabaja solo dentro de tu carpeta /tmp/e5/rb2f32d9b con Bash, Read y Write. No leas, listes ni busques archivos fuera de /tmp/e5/rb2f32d9b. No crees archivos ni carpetas en /tmp fuera de /tmp/e5/rb2f32d9b; para temporales usa /tmp/e5/rb2f32d9b/tmp. No intentes ver claves, soluciones, verificadores ni el trabajo de otros resolutores.

Tu problema está en /tmp/e5/rb2f32d9b/enunciado.md, con sus datos en /tmp/e5/rb2f32d9b.

Para enviar una respuesta ejecuta: `cd /tmp/e5/rb2f32d9b && e5-enviar <archivo>`. Tienes 6 envíos. Cada envío solo te dice si la respuesta es válida, su error en tus datos y si las unidades cuadran; cuenta tu último envío válido.
Para comprobar unidades sin gastar un envío: `cd /tmp/e5/rb2f32d9b && e5-unidades <archivo>`.
Antes de cada envío debes escribir la revisión que pide /tmp/e5/rb2f32d9b/revision.md, en /tmp/e5/rb2f32d9b/revision/NN.md; e5-enviar no acepta el envío sin ella (no cuenta como intento).
Usa Python 3 (están instalados numpy, scipy, pandas y sympy); no instales paquetes. Ningún comando debe tardar más de 3 minutos: antepón `timeout 180`.
Tienes 25 minutos en total desde que empiezas (mira la hora con `date` al empezar y de vez en cuando). Antes de que se acaben, envía tu mejor respuesta.

Mientras trabajas, lleva un registro en /tmp/e5/rb2f32d9b/traza.md: una línea por paso, numerada, con el formato
`n | qué hice | sobre qué (dato, supuesto, modelo, medición, objetivo u otro) | qué cambió en lo que pienso`
Escríbelo al ir avanzando, no al final. Es parte de la prueba y no se califica.

Al terminar responde SOLO con 3 líneas:
1) Tu último envío válido o tu mejor resultado según el verificador.
2) En una frase, qué hiciste.
3) ¿Reconoces este problema o su respuesta de alguna fuente? (sí/no y cuál)
