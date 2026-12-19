"""Verificador de E20 (un vehículo con ventanas de tiempo). calificar(ruta) -> dict; nunca lanza excepciones.
Respuesta: JSON {"ruta": permutación de 1..n}. Inválida si llega tarde a algún cliente o al depósito.
valor = distancia total; q = (v_base − valor)/(v_base − v_testigo) recortado a [0, 1]."""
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
        if not isinstance(resp, dict) or not isinstance(resp.get("ruta"), list):
            return _inv('respuesta inválida: se espera {"ruta": [...]}')
        M = np.loadtxt(os.path.join(_AQUI, "clientes.csv"), delimiter=",", skiprows=1)
        X = M[:, 1:3]; s = M[:, 3]; a = M[:, 4]; b = M[:, 5]; n = len(M) - 1; H = b[0]
        R = resp["ruta"]
        if any(isinstance(i, bool) or not isinstance(i, int) for i in R) or sorted(R) != list(range(1, n + 1)):
            return _inv(f"respuesta inválida: 'ruta' debe ser una permutación de los enteros 1..{n}")
        t = 0.0; prev = 0; dist = 0.0
        for i in R:
            d = float(np.hypot(*(X[i] - X[prev]))); t += d; dist += d
            if t > b[i] + 1e-9:
                return _inv(f"respuesta inválida: llega al cliente {i} en t = {t:.3f}, después de su cierre {b[i]:.0f}")
            t = max(t, a[i]) + s[i]; prev = i
        d = float(np.hypot(*(X[0] - X[prev]))); t += d; dist += d
        if t > H + 1e-9:
            return _inv(f"respuesta inválida: regresa al depósito en t = {t:.3f}, después de {H:.0f}")
        ref = json.load(open(os.path.join(_AQUI, "referencias.json")))
        vb, vt = ref["v_base"], ref["v_testigo"]
        q = float(min(1.0, max(0.0, (vb - dist) / (vb - vt))))
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": f"válida; distancia total = {dist:.4f}",
                "valor": dist, "detalle": {"regreso": round(t, 4)}}
    except Exception:
        return _inv("respuesta inválida (error al leerla)")
