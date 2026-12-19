"""Verificador genérico de predicción: q = exp(-ē/s), ē = error relativo medio."""
import json, math, os
import numpy as np

_D = os.path.dirname(os.path.abspath(__file__))


def _inval(msg):
    return {"q": 0.0, "valido": False, "resuelto": False,
            "retro": "Formato inválido: " + msg, "valor": None, "detalle": {}}


def calificar(ruta_respuesta):
    try:
        with open(os.path.join(_D, "verdad.json")) as f:
            V = json.load(f)
        ids = V["ids"]; yt = np.array([V["y"][i] for i in ids], float); s = float(V["escala"])
        try:
            with open(ruta_respuesta, encoding="utf-8") as f:
                R = json.load(f)
        except Exception:
            return _inval("no es un JSON legible.")
        if not isinstance(R, dict):
            return _inval("la raíz debe ser un objeto.")
        for k in ("y", "sd"):
            if not isinstance(R.get(k), dict):
                return _inval(f"falta el objeto '{k}'.")
            if set(R[k].keys()) != set(ids):
                return _inval(f"'{k}' debe tener exactamente las claves {ids[0]}…{ids[-1]} ({len(ids)}).")
        nota = R.get("nota", "")
        if not isinstance(nota, str) or len(nota) > 600:
            return _inval("'nota' debe ser texto de hasta 600 caracteres.")
        yp, sd = [], []
        for i in ids:
            a, b = R["y"][i], R["sd"][i]
            if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
                return _inval(f"valores no numéricos en '{i}'.")
            if not (math.isfinite(a) and math.isfinite(b)) or b <= 0:
                return _inval(f"'{i}': y debe ser finito y sd finito y > 0.")
            yp.append(float(a)); sd.append(float(b))
        yp = np.array(yp); sd = np.array(sd)
        den = np.full(len(yt), float(np.mean(np.abs(yt)))) if V.get("norm") == "media" else np.abs(yt)
        err = np.abs(yp - yt) / den
        e = float(np.mean(err))
        q = float(math.exp(-e / s))
        z = (yt - yp) / sd
        from scipy.stats import norm
        crps = sd * (z * (2 * norm.cdf(z) - 1) + 2 * norm.pdf(z) - 1 / math.sqrt(math.pi))
        crps_n = float(np.mean(crps / den))
        return {"q": q, "valido": True, "resuelto": q >= 0.95,
                "retro": f"Formato válido ({len(ids)} predicciones recibidas).",
                "valor": e,
                "detalle": {"error_rel_medio": e, "crps": crps_n,
                            "error_rel_por_id": {i: float(x) for i, x in zip(ids, err)}}}
    except Exception as ex:  # nunca lanza
        return _inval("error interno al leer la respuesta (" + type(ex).__name__ + ").")
