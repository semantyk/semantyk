"""Verificador del problema 5.2 (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones."""
import os, json, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_CLAVES = [f"Q{i}" for i in range(1, 21)]
_TOL_EXACTA = 1e-9


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _num(v):
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, (int, float)):
        f = float(v)
    elif isinstance(v, str):
        try: f = float(v.strip())
        except Exception: return None
    else:
        return None
    return f if math.isfinite(f) else None


def _entero(v):
    f = _num(v)
    if f is None or abs(f - round(f)) > 1e-9: return None
    return int(round(f))


def _correcta(tipo, real, resp, tol):
    try:
        if real is None:
            return False
        if tipo == "num":
            f = _num(resp)
            return f is not None and abs(f - real) <= tol * max(1.0, abs(real))
        if tipo == "int":
            return _entero(resp) == real
        if tipo == "str":
            return isinstance(resp, str) and resp.strip().upper() == str(real).strip().upper()
        if tipo == "lista_int":
            if not isinstance(resp, list): return False
            r = [_entero(v) for v in resp]
            return None not in r and r == list(real)
        if tipo == "lista_str":
            if not isinstance(resp, list) or not all(isinstance(v, str) for v in resp): return False
            return [v.strip().upper() for v in resp] == [str(v).upper() for v in real]
    except Exception:
        return False
    return False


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
        if not isinstance(resp, dict):
            return _invalido("respuesta inválida: el JSON debe ser un objeto {\"Q1\": ..., ..., \"Q20\": ...}")
        faltan = [k for k in _CLAVES if k not in resp]
        if faltan:
            return _invalido(f"respuesta inválida: faltan claves ({', '.join(faltan[:5])}{'…' if len(faltan) > 5 else ''})")
        ref = json.load(open(os.path.join(_AQUI, "respuestas.json"), encoding="utf-8"))
        R, T, TOL = ref["respuestas"], ref["tipos"], ref.get("tolerancia_relativa", {})
        bien = {k: bool(_correcta(T[k], R[k], resp[k], TOL.get(k, _TOL_EXACTA))) for k in _CLAVES}
        q = sum(bien.values()) / len(_CLAVES)
        return {"q": q, "valido": True, "resuelto": q == 1.0,
                "retro": "formato válido; se califica al final",
                "valor": sum(bien.values()), "detalle": {"correctas": bien}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
