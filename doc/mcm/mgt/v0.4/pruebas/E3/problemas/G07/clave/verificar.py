# Verificador de prediccion (tipo oculto). Solo stdlib + numpy.
import json, math, os
import numpy as np
_D = os.path.dirname(os.path.abspath(__file__))

def _carga():
    with open(os.path.join(_D, "parametros.json")) as f: par = json.load(f)
    with open(os.path.join(_D, "verdad.json")) as f: ver = json.load(f)
    return par, ver

def _crps_gauss(y, mu, sd):
    z = (y - mu) / sd
    phi = math.exp(-0.5 * z * z) / math.sqrt(2 * math.pi)
    Phi = 0.5 * (1 + math.erf(z / math.sqrt(2)))
    return sd * (z * (2 * Phi - 1) + 2 * phi - 1 / math.sqrt(math.pi))

def calificar(ruta_respuesta):
    out = {"q": 0.0, "valido": False, "resuelto": False, "retro": "", "valor": None, "detalle": {}}
    try:
        par, ver = _carga()
        s = float(par["s_metrica"])
        ids = sorted(ver.keys())
        try:
            with open(ruta_respuesta, encoding="utf-8") as f: r = json.load(f)
        except Exception as e:
            out["retro"] = "Formato inválido: no se pudo leer el JSON (%s)." % type(e).__name__; return out
        if not isinstance(r, dict) or "y" not in r or "sd" not in r:
            out["retro"] = "Formato inválido: faltan las claves 'y' y/o 'sd'."; return out
        y, sd = r["y"], r["sd"]
        if not isinstance(y, dict) or not isinstance(sd, dict):
            out["retro"] = "Formato inválido: 'y' y 'sd' deben ser objetos."; return out
        if sorted(y.keys()) != ids or sorted(sd.keys()) != ids:
            out["retro"] = "Formato inválido: 'y' y 'sd' deben tener exactamente las %d claves pedidas." % len(ids); return out
        nota = r.get("nota", "")
        if not isinstance(nota, str) or len(nota) > 600:
            out["retro"] = "Formato inválido: 'nota' debe ser texto de hasta 600 caracteres."; return out
        errs, crps = [], []
        for k in ids:
            try:
                p = float(y[k]); u = float(sd[k])
            except Exception:
                out["retro"] = "Formato inválido: valor no numérico en '%s'." % k; return out
            if isinstance(y[k], bool) or isinstance(sd[k], bool) or not (math.isfinite(p) and math.isfinite(u)) or u <= 0:
                out["retro"] = "Formato inválido: valores deben ser finitos y sd > 0 ('%s')." % k; return out
            t = float(ver[k])
            errs.append(abs(p - t) / abs(t))
            crps.append(_crps_gauss(t, p, u) / abs(t))
        e = float(np.mean(errs)); q = float(math.exp(-e / s))
        out.update(q=q, valido=True, resuelto=q >= 0.95, valor=e,
                   retro="Formato válido (%d predicciones recibidas)." % len(ids),
                   detalle={"error_rel_medio": e, "crps": float(np.mean(crps)),
                            "error_por_id": {k: float(v) for k, v in zip(ids, errs)}})
        return out
    except Exception as e:
        out["retro"] = "Error interno del verificador (%s)." % type(e).__name__
        return out
