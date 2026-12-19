"""Verificador del problema S07 (instancia nueva del generador de M07) (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: JSON {"y": {"30": …, …, "150": …}, "nota": "<texto>"}. La nota (cómo se reconciliaron las
fuentes) no se califica; se guarda en el detalle para el análisis.
Métrica: ē = error relativo medio de y en los 13 tamaños de la zona oculta; q = max(0, 1 − ē/0,10).
La escala 0,10 es el orden del desacuerdo entre las fuentes: con 1 − ē a secas, cualquier respuesta
apoyada en una sola fuente quedaría en q ≈ 0,8–0,9 y q no distinguiría quién reconcilió las fuentes.
"""
import os, csv, json, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_ESCALA = 0.10
_MAX_NOTA = 600
_RETRO_OK = "formato válido; se califica al final"
_UMBRAL_RESUELTO = 0.95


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
        if not isinstance(resp, dict) or not isinstance(resp.get("y"), dict):
            return _invalido('respuesta inválida: se espera un objeto {"y": {...}, "nota": "..."}')
        nota = resp.get("nota")
        if not isinstance(nota, str) or not nota.strip():
            return _invalido('respuesta inválida: falta "nota" (texto no vacío)')
        if len(nota) > _MAX_NOTA:
            return _invalido(f'respuesta inválida: "nota" excede {_MAX_NOTA} caracteres')
        with open(os.path.join(_AQUI, "zona_real.csv"), newline="") as fh:
            real = {int(f["L"]): float(f["y"]) for f in csv.DictReader(fh)}
        pred = {}
        for k, val in resp["y"].items():
            try:
                L = int(str(k).strip())
            except Exception:
                return _invalido("respuesta inválida: alguna clave de y no es un entero")
            if L not in real or L in pred:
                return _invalido("respuesta inválida: claves de y distintas de los L de zona_x.csv")
            f = _num(val)
            if f is None:
                return _invalido("respuesta inválida: valor de y no numérico o no finito")
            pred[L] = f
        if set(pred) != set(real):
            return _invalido(f"respuesta inválida: y debe tener exactamente {len(real)} claves (los L de zona_x.csv)")
        errores = [abs(pred[L] - real[L]) / abs(real[L]) for L in sorted(real)]
        err = sum(errores) / len(errores)
        q = max(0.0, min(1.0, 1.0 - err / _ESCALA))
        return {"q": q, "valido": True, "resuelto": q >= _UMBRAL_RESUELTO, "retro": _RETRO_OK,
                "valor": err, "detalle": {"err_rel_medio": err, "err_rel_max": max(errores), "nota": nota.strip()}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
