"""Verificador de E19. calificar(ruta) -> dict; nunca lanza excepciones.
Respuesta: JSON {"color": [n enteros en 0..n−1]}. Inválida si algún par de aristas.csv o distintos.csv comparte
color. valor = número de colores distintos; q = (v_base − valor)/(v_base − v_testigo) recortado a [0, 1]."""
import os, json
import numpy as np

_AQUI = os.path.dirname(os.path.abspath(__file__))


def _inv(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg, "valor": None, "detalle": {}}


def calificar(ruta_respuesta):
    try:
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig") as fh:
                resp = json.loads(fh.read())
        except Exception:
            return _inv("respuesta inválida: no se pudo leer como JSON (UTF-8)")
        if not isinstance(resp, dict) or not isinstance(resp.get("color"), list):
            return _inv('respuesta inválida: se espera {"color": [...]}')
        n = len(open(os.path.join(_AQUI, "puntos.csv")).read().strip().splitlines()) - 1
        L = resp["color"]
        if len(L) != n:
            return _inv(f"respuesta inválida: 'color' debe tener exactamente {n} elementos")
        if any(isinstance(t, bool) or not isinstance(t, int) or t < 0 or t >= n for t in L):
            return _inv(f"respuesta inválida: cada color debe ser un entero entre 0 y {n-1}")
        c = np.array(L)
        E = np.loadtxt(os.path.join(_AQUI, "aristas.csv"), delimiter=",", skiprows=1, dtype=int, ndmin=2)
        F = np.loadtxt(os.path.join(_AQUI, "distintos.csv"), delimiter=",", skiprows=1, dtype=int, ndmin=2)
        ce = int((c[E[:, 0]] == c[E[:, 1]]).sum()); cf = int((c[F[:, 0]] == c[F[:, 1]]).sum())
        if ce + cf > 0:
            return _inv(f"respuesta inválida: {ce} arista(s) y {cf} par(es) de distintos.csv con el mismo color")
        valor = int(len(set(L)))
        ref = json.load(open(os.path.join(_AQUI, "referencias.json")))
        vb, vt = ref["v_base"], ref["v_testigo"]
        q = float(min(1.0, max(0.0, (vb - valor) / (vb - vt))))
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": f"válida; colores usados = {valor}",
                "valor": valor, "detalle": {}}
    except Exception:
        return _inv("respuesta inválida (error al leerla)")
