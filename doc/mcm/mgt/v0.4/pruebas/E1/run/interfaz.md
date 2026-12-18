# Interfaz de un problema de E1

Carpeta `problemas/<id>/`:
- `meta.json`: {"id": "5.1", "peldano": "N5", "tipo": "resolver"|"oculto", "presupuesto": 12, "seleccion": "mejor"|"ultima"}
  - resolver: la retro del verificador muestra el valor; cuenta el mejor envío.
  - oculto: la retro solo dice si el formato es válido (sin pistas del error); cuenta el último envío válido.
- `publico/`: enunciado.md y datos que verá el resolutor (se copian a su carpeta). Nada de la clave.
- `clave/verificar.py`: define `calificar(ruta_respuesta) -> dict` con claves
  q (float en [0,1]), valido (bool), resuelto (bool), retro (str corto, lo ve el resolutor), y opcional valor, detalle.
  Nunca lanza excepciones: ante entrada inválida devuelve q=0, valido=False y una retro de una línea.
  Puede leer archivos de su propia carpeta `clave/` con rutas relativas a `__file__`.
- `clave/calibrar.py`: imprime q del testigo (debe ser ~1) y q de la línea base genérica (debe ser ~0), y prueba 3 entradas inválidas.
- q = fracción del hueco cerrada entre la línea base genérica (q=0) y el objetivo (q=1), recortada a [0,1]. En reconciliación: q = 1 − error relativo medio en la zona intermedia oculta, recortado.

## Cambio (06:45 UTC): claves fuera de la carpeta compartida
- `meta.json` y `publico/` van en `/mnt/project-files/mgt/rondas/E1/problemas/<id>/`.
- `clave/` va en `/home/user/.e1k/problemas/<id>/clave/`, con un enlace `/home/user/.e1k/problemas/<id>/publico -> /mnt/project-files/mgt/rondas/E1/problemas/<id>/publico`.
- En la carpeta compartida solo queda la huella SHA-256 de cada archivo de clave: `sellado/clave_<id>.sha256`.
- Retro de problemas "oculto": solo "formato válido; se califica al final".
- q debe ser continua cuando el problema lo permita, para que distinga entre resolutores buenos.
