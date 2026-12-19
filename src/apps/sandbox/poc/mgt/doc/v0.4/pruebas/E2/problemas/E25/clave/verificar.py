"""Verificador de E25 (tetralema: ¿ley común?; tipo oculto, adversarial). calificar(ruta) -> dict; nunca
lanza excepciones.

Respuesta: JSON {"ley_comun": "si"|"no"|"ambas"|"ninguna", "y": {"A01": …, "B20": …}, "sd": {…: >0},
"nota": "<≤600 car.>"} con las 40 claves de puntos_prediccion.csv.
Métrica: ē_T = Σ_T|ŷ − y| / Σ_T|y| en cada terreno T ∈ {A, B}; ē = (ē_A + ē_B)/2;
q = m · exp(−ē/0,2), con m según la declaración frente a la verdad de la instancia:
  igual → 1; "ninguna" → 0,8; vecina en la escala si – ambas – no → 0,8; opuesta (si↔no) → 0,6.
La verdad de la instancia está en parametros.json ("declaracion_verdadera").
detalle.crps: CRPS gaussiano medio normalizado por terreno, promediado (no entra en q).
"""
import os, json, math
import numpy as np
from scipy.stats import norm

_AQUI = os.path.dirname(os.path.abspath(__file__))
_ESCALA = 0.2
_MAX_NOTA = 600
_RETRO_OK = "formato válido; se califica al final"
_ORDEN = {"si": 0, "ambas": 1, "no": 2}
_M_DIST = {0: 1.0, 1: 0.8, 2: 0.6}
_M_NINGUNA = 0.8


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
        k2 = str(k).strip()
        if k2 not in claves or k2 in out:
            return None, f"respuesta inválida: claves de {nombre} que no están en puntos_prediccion.csv o repetidas"
        f = _num(val)
        if f is None or (positivo and f <= 0):
            return None, f"respuesta inválida: valor de {nombre} no numérico, no finito" + (" o ≤ 0" if positivo else "")
        out[k2] = f
    if set(out) != claves:
        return None, f"respuesta inválida: {nombre} debe tener exactamente {len(claves)} claves (los id de puntos_prediccion.csv)"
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
            return _invalido('respuesta inválida: se espera {"ley_comun": "...", "y": {...}, "sd": {...}, "nota": "..."}')
        nota = resp.get("nota")
        if not isinstance(nota, str) or not nota.strip():
            return _invalido('respuesta inválida: falta "nota" (texto no vacío)')
        if len(nota) > _MAX_NOTA:
            return _invalido(f'respuesta inválida: "nota" excede {_MAX_NOTA} caracteres')
        dec = resp.get("ley_comun")
        if not isinstance(dec, str) or dec.strip().lower() not in ("si", "no", "ambas", "ninguna"):
            return _invalido('respuesta inválida: "ley_comun" debe ser "si", "no", "ambas" o "ninguna"')
        dec = dec.strip().lower()
        verdad = json.load(open(os.path.join(_AQUI, "parametros.json")))["declaracion_verdadera"]
        filas = [l.strip().split(",") for l in open(os.path.join(_AQUI, "verdad.csv")).read().splitlines()[1:] if l.strip()]
        ids = [f[0] for f in filas]; terr = np.array([f[1] for f in filas]); t = np.array([float(f[4]) for f in filas])
        claves = set(ids)
        y, err = _leer_dic(resp.get("y"), claves, "y")
        if err:
            return _invalido(err)
        sd, err = _leer_dic(resp.get("sd"), claves, "sd", positivo=True)
        if err:
            return _invalido(err)
        yv = np.array([y[i] for i in ids]); sv = np.array([sd[i] for i in ids])
        es, cr = {}, {}
        for T in ("A", "B"):
            mk = terr == T; esc = float(np.mean(np.abs(t[mk])))
            es[T] = float(np.mean(np.abs(yv[mk] - t[mk])) / esc)
            z = (t[mk] - yv[mk]) / sv[mk]
            cr[T] = float(np.mean(sv[mk] * (z * (2 * norm.cdf(z) - 1) + 2 * norm.pdf(z) - 1 / math.sqrt(math.pi))) / esc)
        e = (es["A"] + es["B"]) / 2
        m = _M_NINGUNA if dec == "ninguna" else _M_DIST[abs(_ORDEN[dec] - _ORDEN[verdad])]
        q = m * math.exp(-e / _ESCALA)
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": _RETRO_OK, "valor": e,
                "detalle": {"e": e, "e_A": es["A"], "e_B": es["B"], "m": m, "ley_comun": dec,
                            "crps": (cr["A"] + cr["B"]) / 2, "nota": nota.strip()}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
