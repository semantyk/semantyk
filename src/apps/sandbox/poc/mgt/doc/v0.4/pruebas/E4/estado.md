# E4: estado para retomar

Actualizado 2026-12-15 14:40 UTC.

- **Listo:** 16 problemas nuevos (problemas/H01–H16, claves en /home/user/.e4k); 4 revisiones (control, placebo, mgt, mgt_sin4); diseño y predicciones selladas (diseno.md; sellos/principal.txt, 14:35:34 UTC, SHA-256 9d22e416308f0e1380a14dfdb716a744aba91adaf08354bd5ee226fe61dbc270).
- **Falta:** calibración (48 corridas control) y, si salen al menos 8 bajo el techo, la ronda principal (de 96 a 144 corridas).
- **Intento de calibración del 12:48 UTC:** no produjo datos. El límite de uso de 5 horas de la cuenta cortó 31 corridas antes del primer envío (una de ellas, además, por un control de seguridad); las otras 17 no arrancaron por el límite de 32 subagentes a la vez. Registro en registros/calibracion_interrumpida.jsonl. Ningún resolutor abrió una clave.
- **Para correr:** arrancar el vigía (`nohup python3 -B run/vigia.py &`), `python3 -B run/preparar.py <Hxx> control <rep> calibracion` por corrida, lanzar en tandas de 30 como máximo. Hay que volver a crear /usr/local/bin/e4-enviar si el contenedor cambió (`exec python3 -B /mnt/project-files/mgt/pruebas/E4/run/enviar.py "$@"`).
- **Riesgo:** las claves viven solo en /home/user/.e4k y se pierden si se reclama el contenedor. Sus hashes están en el sello: se pueden regenerar con el generar.py de cada problema y comprobar.

- **2026-12-15:** reemplazada por E5 (protocolo nuevo, MGT v0.8). No se corrió.
