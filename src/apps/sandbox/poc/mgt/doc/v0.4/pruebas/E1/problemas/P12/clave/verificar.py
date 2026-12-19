"""Verificador del problema M06 (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Métrica: e_i = |ln((ŷ_i + f) / (y_i + f))| en las 11 cargas de la zona oculta, con f = 0,001 (0,1 % de la
duración media de proceso); ē = media. q = max(0, 1 − ē). Para errores pequeños e ≈ error relativo; a
diferencia de éste, castiga por igual sobrestimar y subestimar, lo que importa porque y abarca varios
órdenes de magnitud en la zona.
"""
import os, csv, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_TOL_X = 1e-6
_PISO = 0.001
_RETRO_OK = "formato válido; se califica al final"
_UMBRAL_RESUELTO = 0.95


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _leer_real():
    xs, ys = [], []
    with open(os.path.join(_AQUI, "zona_real.csv"), newline="") as fh:
        for fila in csv.DictReader(fh):
            xs.append(float(fila["rho"])); ys.append(float(fila["y"]))
    return xs, ys


def calificar(ruta_respuesta):
    try:
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig", newline="") as fh:
                texto = fh.read()
        except Exception:
            return _invalido("respuesta inválida: no se pudo leer el archivo")
        filas = [f for f in csv.reader(texto.splitlines()) if any(c.strip() for c in f)]
        if not filas:
            return _invalido("respuesta inválida: archivo vacío")
        enc = [c.strip().lower() for c in filas[0]]
        if "rho" not in enc or "y" not in enc:
            return _invalido("respuesta inválida: faltan las columnas rho,y en el encabezado")
        ix, iy = enc.index("rho"), enc.index("y")
        datos = filas[1:]
        xr, yr = _leer_real()
        if len(datos) != len(xr):
            return _invalido(f"respuesta inválida: se esperaban {len(xr)} filas de datos y hay {len(datos)}")
        usados, errores = set(), []
        for f in datos:
            if len(f) <= max(ix, iy):
                return _invalido("respuesta inválida: fila con columnas faltantes")
            try:
                x, y = float(f[ix]), float(f[iy])
            except Exception:
                return _invalido("respuesta inválida: valor no numérico")
            if not (math.isfinite(x) and math.isfinite(y)):
                return _invalido("respuesta inválida: valor no finito")
            if y < 0:
                return _invalido("respuesta inválida: y negativo")
            j = next((k for k, xv in enumerate(xr) if k not in usados and abs(x - xv) <= _TOL_X * abs(xv)), None)
            if j is None:
                return _invalido("respuesta inválida: algún rho no coincide con zona_x.csv (o está repetido)")
            usados.add(j)
            errores.append(abs(math.log((y + _PISO) / (yr[j] + _PISO))))
        err = sum(errores) / len(errores)
        q = max(0.0, min(1.0, 1.0 - err))
        return {"q": q, "valido": True, "resuelto": q >= _UMBRAL_RESUELTO, "retro": _RETRO_OK,
                "valor": err, "detalle": {"err_log_medio": err, "err_log_max": max(errores)}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
