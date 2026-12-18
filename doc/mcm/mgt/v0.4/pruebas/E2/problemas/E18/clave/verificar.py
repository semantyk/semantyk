"""Verificador de E18. calificar(ruta) -> dict; nunca lanza excepciones.
Respuesta: JSON {"puntos": [[x, y], …]} con n pares. Inválida si algún punto queda fuera del polígono cerrado
(a más de 1e-9 del borde). valor = distancia mínima entre puntos; q = (valor − v_base)/(v_testigo − v_base)."""
import os, json, math
import numpy as np

_AQUI = os.path.dirname(os.path.abspath(__file__))


def _inv(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg, "valor": None, "detalle": {}}


def _dentro(P, V):
    x, y = P[:, 0:1], P[:, 1:2]
    x1, y1 = V[:, 0][None], V[:, 1][None]; x2, y2 = np.roll(V[:, 0], -1)[None], np.roll(V[:, 1], -1)[None]
    den = np.where(y2 == y1, 1e-300, y2 - y1)
    cruza = ((y1 > y) != (y2 > y)) & (x < (x2 - x1) * (y - y1) / den + x1)
    return cruza.sum(1) % 2 == 1


def _dist_borde(P, V):
    A = V; B = np.roll(V, -1, 0); AB = B - A
    t = np.clip(((P[:, None, :] - A[None]) * AB[None]).sum(-1) / (AB ** 2).sum(-1)[None], 0, 1)
    C = A[None] + t[..., None] * AB[None]
    return np.sqrt(((P[:, None, :] - C) ** 2).sum(-1)).min(1)


def calificar(ruta_respuesta):
    try:
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig") as fh:
                resp = json.loads(fh.read())
        except Exception:
            return _inv("respuesta inválida: no se pudo leer como JSON (UTF-8)")
        if not isinstance(resp, dict) or not isinstance(resp.get("puntos"), list):
            return _inv('respuesta inválida: se espera {"puntos": [[x, y], …]}')
        ref = json.load(open(os.path.join(_AQUI, "referencias.json"))); n = ref["n"]
        L = resp["puntos"]
        if len(L) != n:
            return _inv(f"respuesta inválida: 'puntos' debe tener exactamente {n} pares")
        P = []
        for p in L:
            if not isinstance(p, list) or len(p) != 2 or any(isinstance(c, bool) or not isinstance(c, (int, float)) for c in p):
                return _inv("respuesta inválida: cada punto debe ser un par [x, y] de números")
            if not all(math.isfinite(c) for c in p):
                return _inv("respuesta inválida: coordenada no finita")
            P.append([float(p[0]), float(p[1])])
        P = np.array(P)
        V = np.loadtxt(os.path.join(_AQUI, "poligono.csv"), delimiter=",", skiprows=1)
        ok = _dentro(P, V) | (_dist_borde(P, V) <= 1e-9)
        if not ok.all():
            return _inv(f"respuesta inválida: {int((~ok).sum())} punto(s) fuera del polígono (el primero, índice {int(np.argmin(ok))})")
        D = np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1)); np.fill_diagonal(D, np.inf)
        valor = float(D.min())
        vb, vt = ref["v_base"], ref["v_testigo"]
        q = float(min(1.0, max(0.0, (valor - vb) / (vt - vb))))
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": f"válida; distancia mínima = {valor:.6f}",
                "valor": valor, "detalle": {}}
    except Exception:
        return _inv("respuesta inválida (error al leerla)")
