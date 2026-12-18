"""Verificador de E24 (cantidad conservada oculta; tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: JSON {"y": {"x:1": …, "x:60": …, "v:1": …, "v:60": …}, "sd": {mismas claves: >0}, "nota": "…"}
(120 claves: posición y velocidad del experimento 3 en los 60 instantes de tiempos_prediccion.csv).
Métrica: para cada observable o ∈ {x, v}, e_o = media|ô − o| / RMS(o); ē = (e_x + e_v)/2; q = exp(−ē/0,8).
Un oscilador armónico ajustado al experimento 1 da ē ≈ 1,16 (q ≈ 0,23).
detalle.crps: CRPS gaussiano medio normalizado por el RMS de cada observable, promediado (no entra en q).
"""
import os, json, math
import numpy as np
from scipy.stats import norm

_AQUI = os.path.dirname(os.path.abspath(__file__))
_ESCALA = 0.8
_MAX_NOTA = 600
_RETRO_OK = "formato válido; se califica al final"


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _num(v):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    f = float(v)
    return f if math.isfinite(f) else None


def _clave(k):
    o, i = str(k).strip().split(":")
    return o.strip(), int(i)


def _leer_dic(d, claves, nombre, positivo=False):
    if not isinstance(d, dict):
        return None, f'respuesta inválida: falta "{nombre}" (objeto)'
    out = {}
    for k, val in d.items():
        try:
            c = _clave(k)
        except Exception:
            return None, f'respuesta inválida: clave de {nombre} con forma distinta de "x:<id>" o "v:<id>"'
        if c not in claves or c in out:
            return None, f"respuesta inválida: claves de {nombre} fuera de x:1..x:60, v:1..v:60 o repetidas"
        f = _num(val)
        if f is None or (positivo and f <= 0):
            return None, f"respuesta inválida: valor de {nombre} no numérico, no finito" + (" o ≤ 0" if positivo else "")
        out[c] = f
    if set(out) != claves:
        return None, f"respuesta inválida: {nombre} debe tener exactamente {len(claves)} claves (x:1..x:60 y v:1..v:60)"
    return out, None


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
            return _invalido('respuesta inválida: se espera {"y": {...}, "sd": {...}, "nota": "..."}')
        nota = resp.get("nota")
        if not isinstance(nota, str) or not nota.strip():
            return _invalido('respuesta inválida: falta "nota" (texto no vacío)')
        if len(nota) > _MAX_NOTA:
            return _invalido(f'respuesta inválida: "nota" excede {_MAX_NOTA} caracteres')
        real = np.loadtxt(os.path.join(_AQUI, "verdad.csv"), delimiter=",", skiprows=1)
        ids = real[:, 0].astype(int)
        verdad = {"x": real[:, 2], "v": real[:, 3]}
        claves = {(o, int(i)) for o in ("x", "v") for i in ids}
        y, err = _leer_dic(resp.get("y"), claves, "y")
        if err:
            return _invalido(err)
        sd, err = _leer_dic(resp.get("sd"), claves, "sd", positivo=True)
        if err:
            return _invalido(err)
        es, cr = {}, {}
        for o in ("x", "v"):
            t = verdad[o]; p = np.array([y[(o, int(i))] for i in ids]); s = np.array([sd[(o, int(i))] for i in ids])
            rms = float(np.sqrt(np.mean(t ** 2)))
            es[o] = float(np.mean(np.abs(p - t)) / rms)
            z = (t - p) / s
            cr[o] = float(np.mean(s * (z * (2 * norm.cdf(z) - 1) + 2 * norm.pdf(z) - 1 / math.sqrt(math.pi))) / rms)
        e = (es["x"] + es["v"]) / 2
        q = math.exp(-e / _ESCALA)
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": _RETRO_OK, "valor": e,
                "detalle": {"e": e, "e_x": es["x"], "e_v": es["v"], "crps": (cr["x"] + cr["v"]) / 2, "nota": nota.strip()}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
