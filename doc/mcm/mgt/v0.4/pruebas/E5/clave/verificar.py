"""E5: verificador común. calificar(ruta, pid) -> dict. Nunca lanza excepciones."""
import sys, os, json, traceback
import numpy as np
sys.path.insert(0, "/mnt/project-files/mgt/pruebas/E5/run")
import expr as X
K = os.path.dirname(os.path.abspath(__file__)); E = "/mnt/project-files/mgt/pruebas/E5"
def leecsv(p):
    l = open(p).read().strip().splitlines(); h = l[0].split(",")
    a = np.array([[float(x) for x in r.split(",")] for r in l[1:]]); return {c: a[:, i] for i, c in enumerate(h)}
def err_rel(p, y):
    with np.errstate(all="ignore"): r = np.abs(p - y) / np.abs(y)
    r = np.where(np.isfinite(r), r, 1e6); return float(np.median(r))
def calificar(ruta, pid):
    try:
        cfg = json.load(open(f"{K}/problemas/{pid}/config.json")); var = cfg["variables"]; yn = cfg["objetivo"]
        try:
            resp = json.load(open(ruta))
            e, loc, uni, vals = X.leer(resp, var)
        except Exception as ex:
            return {"q": 0.0, "valido": False, "resuelto": False, "retro": f"respuesta inválida: {str(ex)[:200]} (no cuenta como intento)", "no_cuenta": True}
        u, prob = X.dims(e, uni)
        obj = X.unidad(json.load(open(f"{E}/problemas/{pid}/publico/variables.json"))["objetivo"]["unidad"])
        cuadran = (not prob) and all(abs(u[b]-obj[b]) < 1e-9 for b in X.BASES)
        vis = leecsv(f"{E}/problemas/{pid}/publico/datos.csv"); yv = vis.pop(yn)
        pv = X.evaluar(e, loc, vals, vis)
        if not np.all(np.isfinite(pv)):
            return {"q": 0.0, "valido": False, "resuelto": False, "retro": "respuesta inválida: la expresión no da valores finitos en todos tus datos (no cuenta como intento)", "no_cuenta": True}
        ev = err_rel(pv, yv)
        oc = leecsv(f"{K}/problemas/{pid}/oculto.csv"); yo = oc.pop(yn); po = X.evaluar(e, loc, vals, oc); eo = err_rel(po, yo)
        e0, e1 = cfg["e0"], cfg["e1"]
        q = float(np.clip(np.log(e0/max(eo,1e-12))/np.log(e0/e1), 0, 1))
        rec = []
        for j, (txt, ex) in enumerate(cfg["conocidas"]):
            t = leecsv(f"{K}/problemas/{pid}/terreno_{j}.csv"); yk = t.pop("y")
            pk = X.evaluar(e, loc, vals, t); rec.append(err_rel(pk, yk) < 0.05)
        retro = f"válida; error relativo mediano en tus datos: {ev*100:.3g} %; unidades: {'cuadran' if cuadran else 'no cuadran'}"
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": retro, "valor": eo, "detalle": {"err_oculto": eo, "err_visible": ev, "unidades_cuadran": cuadran, "recupera": rec, "falsa": cfg.get("falsa", False)}}
    except Exception:
        return {"q": 0.0, "valido": False, "resuelto": False, "retro": "error interno del verificador", "error_interno": traceback.format_exc()[-800:]}
