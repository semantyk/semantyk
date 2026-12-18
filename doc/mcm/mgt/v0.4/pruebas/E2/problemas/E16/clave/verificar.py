"""Verificador de E16 (corte máximo ponderado). calificar(ruta) -> dict; nunca lanza excepciones.
Respuesta: JSON {"lado": [n enteros 0/1]}. valor = suma de w de las aristas cortadas.
q = (valor − v_base)/(v_testigo − v_base) recortado a [0, 1] (referencias.json)."""
import os, json, math
import numpy as np

_AQUI = os.path.dirname(os.path.abspath(__file__))


def _inv(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg, "valor": None, "detalle": {}}


def calificar(ruta_respuesta):
    try:
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig") as fh:
                texto = fh.read()
        except Exception:
            return _inv("respuesta inválida: no se pudo leer el archivo (UTF-8)")
        try:
            resp = json.loads(texto)
        except Exception:
            return _inv("respuesta inválida: no es JSON válido")
        if not isinstance(resp, dict) or not isinstance(resp.get("lado"), list):
            return _inv('respuesta inválida: se espera {"lado": [...]}')
        A = np.loadtxt(os.path.join(_AQUI, "aristas.csv"), delimiter=",", skiprows=1, dtype=np.int64, ndmin=2)
        n = int(max(A[:, 0].max(), A[:, 1].max())) + 1
        lado = resp["lado"]
        if len(lado) != n:
            return _inv(f"respuesta inválida: 'lado' debe tener exactamente {n} elementos")
        x = []
        for t in lado:
            if isinstance(t, bool) or not isinstance(t, int) or t not in (0, 1):
                return _inv("respuesta inválida: cada elemento de 'lado' debe ser el entero 0 o 1")
            x.append(t)
        x = np.array(x)
        valor = int(A[x[A[:, 0]] != x[A[:, 1]], 2].sum())
        ref = json.load(open(os.path.join(_AQUI, "referencias.json")))
        vb, vt = ref["v_base"], ref["v_testigo"]
        q = float(min(1.0, max(0.0, (valor - vb) / (vt - vb))))
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": f"válida; valor del corte = {valor}",
                "valor": valor, "detalle": {"n_lado1": int(x.sum())}}
    except Exception:
        return _inv("respuesta inválida (error al leerla)")
