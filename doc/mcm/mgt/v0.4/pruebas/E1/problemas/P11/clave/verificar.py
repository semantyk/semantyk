"""Verificador del problema M05 (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Métrica: para cada perfil k de la zona oculta, e_k = ||ŷ − y||₂ / ||y||₂ (contra la verdad sin ruido);
ē = media de e_k. Referencia ē₀ = mismo error de la forma límite de p pequeño (rectángulo de altura 1 y
ancho a). q = max(0, 1 − ē/ē₀): fracción del error de la referencia que la respuesta elimina.
"""
import os, csv, math, json, bisect

_AQUI = os.path.dirname(os.path.abspath(__file__))
_RETRO_OK = "formato válido; se califica al final"
_UMBRAL_RESUELTO = 0.95


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _referencia():
    a = json.load(open(os.path.join(_AQUI, "parametros.json")))["a"]
    perfiles = {}
    with open(os.path.join(_AQUI, "zona_real.csv"), newline="") as fh:
        for f in csv.DictReader(fh):
            perfiles.setdefault(float(f["p"]), []).append((float(f["x"]), float(f["y"])))
    for p in perfiles:
        perfiles[p].sort()
    return a, perfiles


def _err(pred, real):
    num = sum((u - v) ** 2 for u, v in zip(pred, real))
    den = sum(v * v for v in real)
    return math.sqrt(num / den)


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
        if not all(c in enc for c in ("p", "x", "y")):
            return _invalido("respuesta inválida: el encabezado debe tener las columnas p,x,y")
        ip, ix, iy = enc.index("p"), enc.index("x"), enc.index("y")
        a, perfiles = _referencia()
        ps = sorted(perfiles)
        total = sum(len(v) for v in perfiles.values())
        datos = filas[1:]
        if len(datos) != total:
            return _invalido(f"respuesta inválida: se esperaban {total} filas de datos y hay {len(datos)}")
        pred = {p: [None] * len(perfiles[p]) for p in ps}
        for f in datos:
            if len(f) <= max(ip, ix, iy):
                return _invalido("respuesta inválida: fila con columnas faltantes")
            try:
                p, x, y = float(f[ip]), float(f[ix]), float(f[iy])
            except Exception:
                return _invalido("respuesta inválida: valor no numérico")
            if not all(math.isfinite(v) for v in (p, x, y)):
                return _invalido("respuesta inválida: valor no finito")
            pk = next((q for q in ps if abs(p - q) <= 1e-6 * abs(q)), None)
            if pk is None:
                return _invalido("respuesta inválida: algún p no coincide con zona_x.csv")
            xs = [u for u, _ in perfiles[pk]]
            paso = xs[1] - xs[0]
            j = bisect.bisect_left(xs, x)
            cand = [k for k in (j - 1, j) if 0 <= k < len(xs) and abs(xs[k] - x) <= 1e-3 * paso]
            if not cand:
                return _invalido("respuesta inválida: algún x no coincide con zona_x.csv")
            k = cand[0]
            if pred[pk][k] is not None:
                return _invalido("respuesta inválida: par (p,x) repetido")
            pred[pk][k] = y
        e, e0 = [], []
        for p in ps:
            xs = [u for u, _ in perfiles[p]]; ys = [v for _, v in perfiles[p]]
            sombra = [1.0 if abs(u) < a / 2 else (0.5 if abs(u) == a / 2 else 0.0) for u in xs]
            e.append(_err(pred[p], ys)); e0.append(_err(sombra, ys))
        eb, eb0 = sum(e) / len(e), sum(e0) / len(e0)
        q = max(0.0, min(1.0, 1.0 - eb / eb0))
        return {"q": q, "valido": True, "resuelto": q >= _UMBRAL_RESUELTO, "retro": _RETRO_OK,
                "valor": eb, "detalle": {"err_perfiles": [round(v, 5) for v in e], "err_medio": eb,
                                          "err_referencia": eb0}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
