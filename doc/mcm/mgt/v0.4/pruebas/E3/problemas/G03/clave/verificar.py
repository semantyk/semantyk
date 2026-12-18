"""Verificador genérico de predicción (E3). Solo stdlib + numpy + scipy."""
import json, math, os
import numpy as np

_DIR = os.path.dirname(os.path.abspath(__file__))


def _cfg():
    with open(os.path.join(_DIR, "config_verif.json")) as f:
        cfg = json.load(f)
    with open(os.path.join(_DIR, "verdad.json")) as f:
        verdad = json.load(f)
    return cfg, verdad


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": "Formato inválido: " + msg,
            "valor": None, "detalle": {}}


def _crps_gauss(mu, sd, y):
    z = (y - mu) / sd
    pdf = math.exp(-0.5 * z * z) / math.sqrt(2 * math.pi)
    cdf = 0.5 * (1 + math.erf(z / math.sqrt(2)))
    return sd * (z * (2 * cdf - 1) + 2 * pdf - 1 / math.sqrt(math.pi))


def calificar(ruta_respuesta):
    try:
        cfg, verdad = _cfg()
        claves = sorted(verdad.keys())
        try:
            with open(ruta_respuesta, encoding="utf-8") as f:
                r = json.load(f)
        except Exception as e:
            return _invalido("no es JSON legible (%s)" % type(e).__name__)
        if not isinstance(r, dict) or "y" not in r or "sd" not in r:
            return _invalido("faltan las claves 'y' y/o 'sd'")
        y, sd = r["y"], r["sd"]
        if not isinstance(y, dict) or not isinstance(sd, dict):
            return _invalido("'y' y 'sd' deben ser objetos")
        if sorted(y.keys()) != claves or sorted(sd.keys()) != claves:
            return _invalido("'y' y 'sd' deben tener exactamente las claves %s" % ", ".join(claves))
        nota = r.get("nota", "")
        if not isinstance(nota, str) or len(nota) > 600:
            return _invalido("'nota' debe ser texto de hasta 600 caracteres")
        errs, crps = {}, {}
        for k in claves:
            try:
                p = float(y[k]); s = float(sd[k])
            except Exception:
                return _invalido("valor no numérico en '%s'" % k)
            if isinstance(y[k], bool) or isinstance(sd[k], bool) or not math.isfinite(p) or not math.isfinite(s):
                return _invalido("valor no finito en '%s'" % k)
            if s <= 0:
                return _invalido("sd debe ser > 0 en '%s'" % k)
            t = float(verdad[k])
            errs[k] = abs(p - t) / abs(t)
            crps[k] = _crps_gauss(p, s, t) / abs(t)
        e = float(np.mean(list(errs.values())))
        q = float(math.exp(-e / cfg["s"]))
        return {"q": q, "valido": True, "resuelto": q >= 0.95,
                "retro": "Formato válido; respuesta registrada.", "valor": e,
                "detalle": {"error_rel_medio": e, "crps": float(np.mean(list(crps.values()))),
                            "errores": errs}}
    except Exception as e:  # nunca lanza
        return _invalido("error interno al calificar (%s)" % type(e).__name__)
