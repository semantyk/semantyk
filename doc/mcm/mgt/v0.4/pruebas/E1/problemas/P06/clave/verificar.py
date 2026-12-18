"""Verificador del problema 5.1 (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones."""
import os, csv, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_TOL_X = 1e-6
_UMBRAL_RESUELTO = 0.98  # q >= 0.98  <=>  error relativo medio <= 2 %


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _leer_real():
    xs, ys = [], []
    with open(os.path.join(_AQUI, "zona_real.csv"), newline="") as fh:
        for fila in csv.DictReader(fh):
            xs.append(float(fila["x"])); ys.append(float(fila["y"]))
    return xs, ys


def calificar(ruta_respuesta):
    try:
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig", newline="") as fh:
                texto = fh.read()
        except Exception:
            return _invalido("respuesta inválida: no se pudo leer el archivo")
        if not texto.strip():
            return _invalido("respuesta inválida: archivo vacío")
        filas = list(csv.reader(texto.splitlines()))
        filas = [f for f in filas if any(c.strip() for c in f)]
        if not filas:
            return _invalido("respuesta inválida: archivo vacío")
        enc = [c.strip().lower() for c in filas[0]]
        if "x" not in enc or "y" not in enc:
            return _invalido("respuesta inválida: faltan las columnas x,y en el encabezado")
        ix, iy = enc.index("x"), enc.index("y")
        datos = filas[1:]
        xr, yr = _leer_real()
        if len(datos) != len(xr):
            return _invalido(f"respuesta inválida: se esperaban {len(xr)} filas de datos y hay {len(datos)}")
        pares = []
        for f in datos:
            if len(f) <= max(ix, iy):
                return _invalido("respuesta inválida: fila con columnas faltantes")
            try:
                x = float(f[ix]); y = float(f[iy])
            except Exception:
                return _invalido("respuesta inválida: valor no numérico")
            if not (math.isfinite(x) and math.isfinite(y)):
                return _invalido("respuesta inválida: valor no finito")
            pares.append((x, y))
        usados = set(); errores = []
        for x, y in pares:
            j = None
            for k, xv in enumerate(xr):
                if k not in usados and abs(x - xv) <= _TOL_X * abs(xv):
                    j = k; break
            if j is None:
                return _invalido("respuesta inválida: algún x no coincide con zona_x.csv (o está repetido)")
            usados.add(j)
            errores.append(abs(y - yr[j]) / abs(yr[j]))
        err = sum(errores) / len(errores)
        q = max(0.0, min(1.0, 1.0 - err))
        return {"q": q, "valido": True, "resuelto": q >= _UMBRAL_RESUELTO,
                "retro": "formato válido; se califica al final",
                "valor": err, "detalle": {"err_rel_medio": err, "err_rel_max": max(errores)}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
