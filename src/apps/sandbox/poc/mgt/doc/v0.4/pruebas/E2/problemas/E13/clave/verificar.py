"""Verificador del problema E13 (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: JSON {"y": {"U|AÑO": v}, "sd": {"U|AÑO": s>0}, "nota": "..."}.
Métrica: ē = error relativo medio; q = exp(-ē/0.07). detalle.crps = CRPS gaussiano medio normalizado por |verdad|.
"""
import os, csv, json, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_S = 0.07
_MAX_NOTA = 600
_RETRO_OK = "formato válido; se califica al final"


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _num(v):
    if isinstance(v, bool) or not isinstance(v, (int, float, str)):
        return None
    try:
        f = float(v)
    except Exception:
        return None
    return f if math.isfinite(f) else None


def _crps(mu, s, y):
    z = (y - mu) / s
    phi = math.exp(-0.5 * z * z) / math.sqrt(2 * math.pi)
    Phi = 0.5 * (1 + math.erf(z / math.sqrt(2)))
    return s * (z * (2 * Phi - 1) + 2 * phi - 1 / math.sqrt(math.pi))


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
        with open(os.path.join(_AQUI, "objetivos_real.csv"), newline="") as fh:
            real = {f"{f['unidad']}|{f['anio']}": float(f["valor"]) for f in csv.DictReader(fh)}
        y = {str(k).strip().upper(): val for k, val in resp["y"].items()}
        sd = {str(k).strip().upper(): val for k, val in resp["sd"].items()}
        if set(y) != set(real):
            return _invalido(f'respuesta inválida: "y" debe tener exactamente las {len(real)} claves de objetivos.csv')
        if set(sd) != set(real):
            return _invalido(f'respuesta inválida: "sd" debe tener exactamente las {len(real)} claves de objetivos.csv')
        errs, crps = [], []
        for k, verdad in real.items():
            mu, s = _num(y[k]), _num(sd[k])
            if mu is None:
                return _invalido(f"respuesta inválida: valor no numérico o no finito en y[{k}]")
            if s is None or s <= 0:
                return _invalido(f"respuesta inválida: sd[{k}] debe ser un número finito > 0")
            errs.append(abs(mu - verdad) / abs(verdad))
            crps.append(_crps(mu, s, verdad) / abs(verdad))
        e = sum(errs) / len(errs)
        q = max(0.0, min(1.0, math.exp(-e / _S)))
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": _RETRO_OK, "valor": e,
                "detalle": {"err_rel_medio": e, "err_rel_max": max(errs), "crps": sum(crps) / len(crps),
                            "n": len(errs), "nota": nota.strip()}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
