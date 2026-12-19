# E1 · Scripts

Los cuatro primeros son los scripts tal como corrieron esa noche. Sus rutas son las de entonces: la ronda vivía en `mgt/rondas/E1/` y las claves en una carpeta fuera del proyecto, `~/.e1k/`, que los resolutores no veían. Esas carpetas ya no existen; su contenido está en esta carpeta `E1/`. Para E2 conviene un solo script con las rutas como parámetros.

| Script | Qué hace |
| --- | --- |
| `preparar.py` | Crea la carpeta temporal de cada corrida con `publico/`, el método del brazo y la instrucción |
| `enviar.py` | Recibe un envío del resolutor, llama al verificador de la clave, aplica el presupuesto y registra el envío |
| `calificar.py` | Califica todas las corridas a ciegas; `--abrir` agrega el brazo |
| `vigia.py` | Registra con inotify cada apertura de los archivos de claves, para auditar |
| `interfaz.md` | Contrato entre generador, verificador y envío |
| `sat_disc.py` | Comprobación aparte: una sucesión de discrepancia 2 y largo 1 160 existe (SAT, 474 s) |
| `migrar.py` | Pasó la ronda a esta estructura y armó `corridas.jsonl` y `transcripciones/` |
| `analizar.py` | Efectos pareados con IC 95 % desde `corridas.jsonl`. Corre sobre los archivos de ahora |
| `verificar_sellos.py` | Comprueba los sellos contra los archivos de ahora. Corre sobre los archivos de ahora |

Uso: `python3 run/analizar.py` y `python3 run/verificar_sellos.py` desde `E1/`.
