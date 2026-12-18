"""Verificador de E23 (sistema lineal + sensor que satura; tipo oculto, adversarial).
calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: JSON {"y": {"<registro>:<n>": v, …}, "sd": {mismas claves: >0}, "nota": "<≤600 car.>"} con
las 1200 claves de prueba.csv ("0:0" … "2:399").
Métrica: ē = Σ|ŷ − y| / Σ|y| (error absoluto medio relativo a la magnitud media de la lectura real, sin
ruido); q = exp(−ē/0,3). Un ajuste lineal directo entrada→lectura da ē ≈ 0,46 (q ≈ 0,21).
detalle.crps: CRPS gaussiano medio dividido por la media de |y| (no entra en q).
"""
import os, json, math
import numpy as np
from scipy.stats import norm

_AQUI = os.path.dirname(os.path.abspath(__file__))
_ESCALA = 0.3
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
    a, b = str(k).strip().split(":")
    return int(a), int(b)


def _leer_dic(d, claves, nombre, positivo=False):
    if not isinstance(d, dict):
        return None, f'respuesta inválida: falta "{nombre}" (objeto)'
    out = {}
    for k, val in d.items():
        try:
            c = _clave(k)
        except Exception:
            return None, f'respuesta inválida: clave de {nombre} con forma distinta de "registro:n"'
        if c not in claves or c in out:
            return None, f"respuesta inválida: claves de {nombre} que no están en prueba.csv o repetidas"
        f = _num(val)
        if f is None or (positivo and f <= 0):
            return None, f"respuesta inválida: valor de {nombre} no numérico, no finito" + (" o ≤ 0" if positivo else "")
        out[c] = f
    if set(out) != claves:
        return None, f"respuesta inválida: {nombre} debe tener exactamente {len(claves)} claves (las filas de prueba.csv)"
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
        real = np.loadtxt(os.path.join(_AQUI, "prueba_real.csv"), delimiter=",", skiprows=1)
        orden = [(int(a), int(b)) for a, b in real[:, :2]]
        t = real[:, 2]
        claves = set(orden)
        y, err = _leer_dic(resp.get("y"), claves, "y")
        if err:
            return _invalido(err)
        sd, err = _leer_dic(resp.get("sd"), claves, "sd", positivo=True)
        if err:
            return _invalido(err)
        yv = np.array([y[c] for c in orden]); sv = np.array([sd[c] for c in orden])
        escala = float(np.mean(np.abs(t)))
        e = float(np.mean(np.abs(yv - t)) / escala)
        q = math.exp(-e / _ESCALA)
        z = (t - yv) / sv
        crps = sv * (z * (2 * norm.cdf(z) - 1) + 2 * norm.pdf(z) - 1 / math.sqrt(math.pi))
        grande = np.abs(t) > np.quantile(np.abs(t), 0.75)
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": _RETRO_OK, "valor": e,
                "detalle": {"e": e, "crps": float(np.mean(crps) / escala),
                            "e_cuartil_superior": float(np.mean(np.abs(yv - t)[grande]) / np.mean(np.abs(t)[grande])),
                            "nota": nota.strip()}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
