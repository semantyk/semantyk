"""Verificador de E22 (dos micrófonos; tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: JSON {"y": {"16000": v, …, "19999": v}, "sd": {mismas claves: >0}, "nota": "<≤600 car.>"}.
Objetivo: contribución de la fuente A a la señal del micrófono 1 en n = 16000..19999.
Métrica: ρ = correlación de Pearson (con signo, sin desplazamiento) entre y y el objetivo;
q = exp(−(1 − ρ)/0,2). Registrar el micrófono 1 tal cual da q ≈ 0,19.
detalle.crps: CRPS gaussiano medio de (y, sd) dividido por la desviación estándar del objetivo (no entra en q).
"""
import os, json, math
import numpy as np
from scipy.stats import norm

_AQUI = os.path.dirname(os.path.abspath(__file__))
_ESCALA = 0.2
_MAX_NOTA = 600
_RETRO_OK = "formato válido; se califica al final"


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _num(v):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    f = float(v)
    return f if math.isfinite(f) else None


def _leer_dic(d, claves, nombre, positivo=False):
    if not isinstance(d, dict):
        return None, f'respuesta inválida: falta "{nombre}" (objeto)'
    out = {}
    for k, val in d.items():
        try:
            n = int(str(k).strip())
        except Exception:
            return None, f"respuesta inválida: alguna clave de {nombre} no es un entero"
        if n not in claves or n in out:
            return None, f"respuesta inválida: claves de {nombre} fuera de 16000..19999 o repetidas"
        f = _num(val)
        if f is None or (positivo and f <= 0):
            return None, f"respuesta inválida: valor de {nombre} no numérico, no finito" + (" o ≤ 0" if positivo else "")
        out[n] = f
    if set(out) != claves:
        return None, f"respuesta inválida: {nombre} debe tener exactamente {len(claves)} claves (16000..19999)"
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
        real = np.loadtxt(os.path.join(_AQUI, "objetivo.csv"), delimiter=",", skiprows=1)
        ns = real[:, 0].astype(int); t = real[:, 1]
        claves = set(int(n) for n in ns)
        y, err = _leer_dic(resp.get("y"), claves, "y")
        if err:
            return _invalido(err)
        sd, err = _leer_dic(resp.get("sd"), claves, "sd", positivo=True)
        if err:
            return _invalido(err)
        yv = np.array([y[int(n)] for n in ns]); sv = np.array([sd[int(n)] for n in ns])
        if np.std(yv) == 0:
            rho = 0.0
        else:
            rho = float(np.corrcoef(yv, t)[0, 1])
        q = math.exp(-(1 - rho) / _ESCALA)
        z = (t - yv) / sv
        crps = sv * (z * (2 * norm.cdf(z) - 1) + 2 * norm.pdf(z) - 1 / math.sqrt(math.pi))
        crps_n = float(np.mean(crps) / np.std(t))
        esc = float(np.dot(yv - yv.mean(), t - t.mean()) / max(np.dot(yv - yv.mean(), yv - yv.mean()), 1e-300))
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": _RETRO_OK, "valor": rho,
                "detalle": {"rho": rho, "crps": crps_n, "rmse_rel": float(np.sqrt(np.mean((yv - t) ** 2)) / np.std(t)),
                            "escala_optima": esc, "nota": nota.strip()}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
