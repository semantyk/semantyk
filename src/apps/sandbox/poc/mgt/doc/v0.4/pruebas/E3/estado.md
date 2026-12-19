# E3: estado para retomar

Actualizado 2026-12-15 12:40 UTC.

- Ronda cerrada. Informe en informe.md.
- Diseño sellado: diseno.md; sello en sellos/principal.txt (SHA-256 5d9598e6034a5bc4142c06ef756ca86d78bed0c56b99b0fb5496051366f4ea38, 12:26:16 UTC).
- Calibración: 45 corridas control (15 × 3). Principal: 27 corridas (G05, G07, G14 × 3 brazos × 3 réplicas), 12:26–12:32 UTC. Todo en corridas.jsonl; asignación corrida → brazo en registros/asignacion.jsonl.
- Claves copiadas a problemas/Gxx/clave al cerrar. Vigía detenido; su registro en registros/acceso.log.
- Para replicar: run/preparar.py arma la carpeta de corrida y copia la revisión del brazo; /usr/local/bin/e3-enviar → run/enviar.py (exige revision/NN.md con las cinco secciones). El contenedor se pierde: hay que volver a crear /usr/local/bin/e3-enviar y /home/user/.e3k desde problemas/Gxx/clave.
- Pendiente para la siguiente ronda: un /tmp propio por corrida (P30) y problemas bajo el techo (P29).
