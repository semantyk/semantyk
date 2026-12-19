#!/usr/bin/env python3
# Verificador de prediccion: q = exp(-e/S), e = media |y_pred - y_real| / ESCALA.
import json, math, os
K = os.path.dirname(os.path.abspath(__file__))
REAL = "B_real.csv"; COL = "B"; S = 0.13
MODO = "escala_max"   # error absoluto / max(y_real)

def _real():
    d = {}
    with open(os.path.join(K, REAL)) as f:
        cab = f.readline().strip().split(",")
        j = cab.index(COL)
        for l in f:
            p = l.strip().split(",")
            if len(p) > j: d[p[0]] = float(p[j])
    return d

def calificar(ruta):
    out = {"q": 0.0, "valido": False, "resuelto": False, "retro": "", "valor": None, "detalle": {}}
    try:
        real = _real()
        try:
            r = json.load(open(ruta))
        except Exception as e:
            out["retro"] = "JSON ilegible"; return out
        if not isinstance(r, dict) or "y" not in r or "sd" not in r:
            out["retro"] = "faltan claves 'y' o 'sd'"; return out
        y, sd = r["y"], r["sd"]
        if not isinstance(y, dict) or not isinstance(sd, dict) or set(y) != set(real) or set(sd) != set(real):
            out["retro"] = f"'y' y 'sd' deben tener exactamente las {len(real)} claves pedidas"; return out
        yp, sp = {}, {}
        for k in real:
            a, b = y[k], sd[k]
            if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
                out["retro"] = f"valor no numerico en {k}"; return out
            if not (math.isfinite(a) and math.isfinite(b)) or b <= 0:
                out["retro"] = f"valor no finito o sd <= 0 en {k}"; return out
            yp[k], sp[k] = float(a), float(b)
        nota = r.get("nota", "")
        if not isinstance(nota, str) or len(nota) > 600:
            out["retro"] = "'nota' debe ser texto de hasta 600 caracteres"; return out
        esc = max(abs(v) for v in real.values())
        errs = {}
        for k, v in real.items():
            if MODO == "escala_max":
                errs[k] = abs(yp[k] - v) / esc
            else:
                errs[k] = abs(yp[k] - v) / abs(v)
        e = sum(errs.values()) / len(errs)
        q = math.exp(-e / S)
        cr = 0.0
        for k, v in real.items():
            z = (v - yp[k]) / sp[k]
            phi = math.exp(-z * z / 2) / math.sqrt(2 * math.pi); Phi = 0.5 * (1 + math.erf(z / math.sqrt(2)))
            crps = sp[k] * (z * (2 * Phi - 1) + 2 * phi - 1 / math.sqrt(math.pi))
            cr += crps / (esc if MODO == "escala_max" else abs(v))
        out.update(q=q, valido=True, resuelto=q >= 0.95, retro="formato valido", valor=e,
                   detalle={"error_medio": e, "crps": cr / len(real), "errores": errs})
        return out
    except Exception as ex:
        out["retro"] = "error interno del verificador"; out["detalle"] = {"ex": str(ex)}; return out

if __name__ == "__main__":
    import sys; print(json.dumps(calificar(sys.argv[1]), indent=1))
