"""Verificador del problema E06 (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: JSON {"y": {"<x>": número, …}, "sd": {"<x>": número > 0, …}, "nota": "<texto ≤ 600>"},
con exactamente las claves de zona_x.csv (columna t). La nota no se califica.
Métrica: ē = error absoluto medio en los 20 días dividido por el máximo de y_real en la zona.
q = exp(−ē/0.25). La escala 0.25 es una constante del diseño (no de la instancia): con ella la referencia
ingenua cae en q ≈ 0,15–0,40 en esta instancia y, en mediana, en el rango del generador (calibrar.py --semillas).
detalle.crps: CRPS gaussiano medio con la misma normalización que ē (no entra en q).
"""
import os, csv, json, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_S = 0.25
_NORMA = "pico"          # "rel": |e|/|y| punto a punto; "pico": |e|/max|y| de la zona
_XCOL = "t"
_MAX_NOTA = 600
_RETRO_OK = "formato válido; se califica al final"
_UMBRAL_RESUELTO = 0.95


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg, "valor": None, "detalle": {}}


def _num(v):
    if isinstance(v, bool) or not isinstance(v, (int, float, str)):
        return None
    try:
        f = float(v)
    except Exception:
        return None
    return f if math.isfinite(f) else None


def leer_real():
    with open(os.path.join(_AQUI, "zona_real.csv"), newline="") as fh:
        filas = list(csv.DictReader(fh))
    return [float(f[_XCOL]) for f in filas], [float(f["y"]) for f in filas]


def _crps_gauss(mu, sd, y):
    z = (y - mu) / sd
    pdf = math.exp(-0.5 * z * z) / math.sqrt(2 * math.pi)
    cdf = 0.5 * (1 + math.erf(z / math.sqrt(2)))
    return sd * (z * (2 * cdf - 1) + 2 * pdf - 1 / math.sqrt(math.pi))


def puntuar(pred, sd, real):
    """pred, sd, real: listas alineadas. Devuelve (q, ē, detalle)."""
    if _NORMA == "pico":
        esc = [max(abs(r) for r in real)] * len(real)
    else:
        esc = [abs(r) for r in real]
    errs = [abs(p - r) / e for p, r, e in zip(pred, real, esc)]
    eb = sum(errs) / len(errs)
    q = math.exp(-eb / _S)
    crps = sum(_crps_gauss(p, s, r) / e for p, s, r, e in zip(pred, sd, real, esc)) / len(real)
    return q, eb, {"err_medio": eb, "err_max": max(errs), "crps": crps}


def _clave(k, xs):
    try:
        f = float(str(k).strip())
    except Exception:
        return None
    for i, x in enumerate(xs):
        if abs(f - x) <= 1e-9 * max(1.0, abs(x)):
            return i
    return None


def calificar(ruta_respuesta):
    try:
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig") as fh:
                texto = fh.read()
        except Exception:
            return _invalido("respuesta inválida: no se pudo leer el archivo (UTF-8)")
        if not texto.strip():
            return _invalido("respuesta inválida: archivo vacío")
        try:
            resp = json.loads(texto)
        except Exception:
            return _invalido("respuesta inválida: no es JSON válido")
        if not isinstance(resp, dict) or not isinstance(resp.get("y"), dict) or not isinstance(resp.get("sd"), dict):
            return _invalido('respuesta inválida: se espera {"y": {...}, "sd": {...}, "nota": "..."}')
        nota = resp.get("nota")
        if not isinstance(nota, str) or not nota.strip():
            return _invalido('respuesta inválida: falta "nota" (texto no vacío)')
        if len(nota) > _MAX_NOTA:
            return _invalido(f'respuesta inválida: "nota" excede {_MAX_NOTA} caracteres')
        xs, real = leer_real()
        n = len(xs)
        vals = {}
        for nombre in ("y", "sd"):
            d = resp[nombre]
            if len(d) != n:
                return _invalido(f'respuesta inválida: "{nombre}" debe tener exactamente {n} claves (las de zona_x.csv)')
            arr = [None] * n
            for k, v in d.items():
                i = _clave(k, xs)
                if i is None or arr[i] is not None:
                    return _invalido(f'respuesta inválida: claves de "{nombre}" distintas de las de zona_x.csv')
                f = _num(v)
                if f is None:
                    return _invalido(f'respuesta inválida: valor de "{nombre}" no numérico o no finito')
                if nombre == "sd" and f <= 0:
                    return _invalido('respuesta inválida: cada "sd" debe ser > 0')
                arr[i] = f
            vals[nombre] = arr
        q, eb, det = puntuar(vals["y"], vals["sd"], real)
        det["nota"] = nota.strip()
        return {"q": q, "valido": True, "resuelto": q >= _UMBRAL_RESUELTO, "retro": _RETRO_OK,
                "valor": eb, "detalle": det}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
