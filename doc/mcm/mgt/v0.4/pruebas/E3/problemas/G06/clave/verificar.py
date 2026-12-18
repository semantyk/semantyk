#!/usr/bin/env python3
# q = F1 de los pares (idA, idB) contra los pares verdaderos.
import json, os
K = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G06/publico"

def _ids(nombre):
    s = set()
    try:
        with open(os.path.join(PUB, nombre)) as f:
            f.readline()
            for l in f:
                if l.strip(): s.add(l.split(",")[0])
    except Exception:
        pass
    return s

def calificar(ruta):
    out = {"q": 0.0, "valido": False, "resuelto": False, "retro": "", "valor": None, "detalle": {}}
    try:
        real = set()
        with open(os.path.join(K, "pares_reales.csv")) as f:
            f.readline()
            for l in f:
                a, b = l.strip().split(","); real.add((a, b))
        IA = {a for a, _ in real} | _ids("catalogo_A.csv"); IB = {b for _, b in real} | _ids("catalogo_B.csv")
        try:
            r = json.load(open(ruta))
        except Exception:
            out["retro"] = "JSON ilegible"; return out
        if not isinstance(r, dict) or not isinstance(r.get("pares"), list):
            out["retro"] = "falta la lista 'pares'"; return out
        nota = r.get("nota", "")
        if not isinstance(nota, str) or len(nota) > 600:
            out["retro"] = "'nota' debe ser texto de hasta 600 caracteres"; return out
        P = set(); ua, ub = set(), set()
        for p in r["pares"]:
            if not (isinstance(p, list) and len(p) == 2 and all(isinstance(z, str) for z in p)):
                out["retro"] = "cada par debe ser [idA, idB] (dos textos)"; return out
            a, b = p
            if a not in IA or b not in IB:
                out["retro"] = f"id desconocido en el par {p}"; return out
            if a in ua or b in ub:
                out["retro"] = f"id repetido en el par {p}: cada objeto aparece a lo sumo una vez"; return out
            ua.add(a); ub.add(b); P.add((a, b))
        tp = len(P & real)
        prec = tp / len(P) if P else 0.0; rec = tp / len(real) if real else 0.0
        f1 = 2 * prec * rec / (prec + rec) if prec + rec > 0 else 0.0
        out.update(q=f1, valido=True, resuelto=f1 >= 0.95, retro="formato valido", valor=f1,
                   detalle={"precision": prec, "recall": rec, "n_enviados": len(P), "aciertos": tp})
        return out
    except Exception as ex:
        out["retro"] = "error interno del verificador"; out["detalle"] = {"ex": str(ex)}; return out

if __name__ == "__main__":
    import sys; print(json.dumps(calificar(sys.argv[1]), indent=1))
