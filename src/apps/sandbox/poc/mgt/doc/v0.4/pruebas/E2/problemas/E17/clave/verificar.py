"""Verificador de E17 (RCPSP). calificar(ruta) -> dict; nunca lanza excepciones.
Respuesta: JSON {"inicio": [n enteros ≥ 0]}. Inválida si viola precedencias o capacidades.
valor = duración total; q = (v_base − valor)/(v_base − v_testigo) recortado a [0, 1]."""
import os, json, csv
import numpy as np

_AQUI = os.path.dirname(os.path.abspath(__file__))


def _inv(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg, "valor": None, "detalle": {}}


def _leer():
    filas = list(csv.DictReader(open(os.path.join(_AQUI, "tareas.csv"))))
    caps = list(csv.DictReader(open(os.path.join(_AQUI, "recursos.csv"))))
    K = len(caps); R = np.array([int(c["capacidad"]) for c in caps])
    d = np.array([int(f["duracion"]) for f in filas]); r = np.array([[int(f[f"r{k+1}"]) for k in range(K)] for f in filas])
    pred = [[int(x) for x in f["predecesoras"].split(";") if x != ""] for f in filas]
    return d, r, R, pred


def calificar(ruta_respuesta):
    try:
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig") as fh:
                resp = json.loads(fh.read())
        except Exception:
            return _inv("respuesta inválida: no se pudo leer como JSON (UTF-8)")
        if not isinstance(resp, dict) or not isinstance(resp.get("inicio"), list):
            return _inv('respuesta inválida: se espera {"inicio": [...]}')
        d, r, R, pred = _leer(); n = len(d)
        L = resp["inicio"]
        if len(L) != n:
            return _inv(f"respuesta inválida: 'inicio' debe tener exactamente {n} elementos")
        S = []
        for t in L:
            if isinstance(t, bool) or not isinstance(t, int) or t < 0 or t > 100000:
                return _inv("respuesta inválida: cada inicio debe ser un entero entre 0 y 100000")
            S.append(t)
        S = np.array(S)
        for j in range(n):
            for p in pred[j]:
                if S[j] < S[p] + d[p]:
                    return _inv(f"respuesta inválida: la tarea {j} empieza antes de que termine su predecesora {p}")
        # capacidades: eventos ordenados (fin antes que inicio en el mismo instante)
        ev = sorted([(int(S[j]), 1, j) for j in range(n) if d[j] > 0] + [(int(S[j] + d[j]), 0, j) for j in range(n) if d[j] > 0])
        uso = np.zeros(len(R), dtype=np.int64)
        for t, tipo, j in ev:
            if tipo == 0: uso -= r[j]
            else:
                uso += r[j]
                if (uso > R).any():
                    k = int(np.argmax(uso - R))
                    return _inv(f"respuesta inválida: en t = {t} el recurso r{k+1} usa {int(uso[k])} > capacidad {int(R[k])}")
        valor = int((S + d).max())
        ref = json.load(open(os.path.join(_AQUI, "referencias.json")))
        vb, vt = ref["v_base"], ref["v_testigo"]
        q = float(min(1.0, max(0.0, (vb - valor) / (vb - vt))))
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": f"válida; duración total = {valor}",
                "valor": valor, "detalle": {}}
    except Exception:
        return _inv("respuesta inválida (error al leerla)")
