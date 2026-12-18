<!-- Extraído de prompt_mgt_v6.md (archivo del chat "⚙ MGT (v0.5) • MCM", 36.886 bytes). Solo se copió el criterio; las 20 tareas de la prueba de diagnóstico se omiten (el chat solo entrega los primeros 32 KB). -->
# Criterio MGT v6 (congelado para la prueba "Encuentra el lema", huella c4e959a7…)

Cambio respecto a v5 (aprendido en la Ronda 4): la v5 acertaba arquitectura y barrera, pero su lema reformulaba la meta o refinaba una herramienta vieja y se quedaba dentro de la barrera.

1. Hueco: doble isología (forma inicial, forma final, qué no se conecta).
2. Supuestos y consenso: el consenso pesa como evidencia.
3. Barrera: nombrar el INVARIANTE concreto que bloquea a la herramienta estándar (qué cantidad no se controla, qué pérdida aparece y dónde).
4. Generar ≥3 lemas candidatos con operaciones del catálogo (cambiar de nivel, invertir la dirección, sustituir, acoplar, distinguir, aprovechar la pérdida, unificar focos, agregar una forma). Cada lema debe cumplir:
   a. No ser equivalente a la meta ni a la reducción ya conocida (prueba: si el lema implica la meta en una línea y la meta implica el lema, se descarta).
   b. Introducir un OBJETO NUEVO que no está en el enunciado (una cantidad monitor, una construcción, una estructura auxiliar).
   c. Declarar su BALANCE cuantitativo: qué crece (ganancia), qué error se paga (pérdida) y por qué la ganancia vence a la pérdida, con órdenes de magnitud.
   d. Decir qué parte del invariante de la barrera rompe.
5. Medir: probar cada candidato en un caso de juguete o caso límite (a mano o con código). Un candidato que falla en el juguete se descarta; la falla es un dato para generar el siguiente.
6. Elegir: el candidato con balance más claro y que sobrevive al juguete; preferir "arquitectura estándar + lema nuevo"; rechazar los que se quedan dentro del invariante o vacían el caso difícil.
7. Esbozar cómo el lema, insertado en la arquitectura estándar, cierra el hueco.

## Instrucciones de entrega que acompañaban al criterio (prueba de diagnóstico)
- Sin búsqueda web ni fuentes externas; se permite código para casos de juguete.
- Entregar solo resultados, no el razonamiento completo (cambio hecho para evitar el filtro de seguridad).
- Formato por tarea: MGT (barrera, 3 candidatos con objeto nuevo y balance, juguete, elegido) · Barrera · Arquitectura · Lema · Esbozo.
