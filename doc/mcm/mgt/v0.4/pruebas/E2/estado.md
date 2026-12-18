# E2: estado para retomar

Actualizado 2026-12-15 12:00 UTC.

- Diseño sellado: diseno.md; sello en sellos/principal.txt (SHA-256 d2ff2b537fdaae6b59d4b5250cc9747bc7b729ea7630bac91eeea867700f65f7, 11:41:25 UTC).
- Calibración: 25 corridas control, fase "calibracion" (registros/ y /home/user/.e2k/asignacion.jsonl). Hecha.
- Principal: 40 corridas hechas y calificadas (11:42–11:58 UTC). Informe en informe.md.
- Claves: /home/user/.e2k (700). Vigía: `nohup python3 -B /mnt/project-files/mgt/pruebas/E2/run/vigia.py &` (registra en .e2k/acceso.log). Envíos: /usr/local/bin/e2-enviar → run/enviar.py.
- Si se cae la sesión: /tmp y /home/user se pierden con el contenedor. Lo que queda en el proyecto: registros/ (calificaciones), transcripciones/<corrida>/ (prompt y envíos), diseño y sello. La asignación corrida → brazo está en .e2k; copiarla al cerrar la ronda.
- Ronda cerrada. Claves copiadas a problemas/Exx/clave al cerrar; asignación en corridas.jsonl. Siguiente ronda (E3) necesita problemas nuevos.
