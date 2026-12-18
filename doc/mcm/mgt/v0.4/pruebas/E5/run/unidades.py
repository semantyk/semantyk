#!/usr/bin/env python3
"""e5-unidades <respuesta.json>: dice las unidades de tu expresión y si cuadran con las del objetivo. No es un envío."""
import sys, os, json
sys.path.insert(0, "/mnt/project-files/mgt/pruebas/E5/run")
import expr as X
def main():
    if len(sys.argv) != 2: print("uso: e5-unidades <respuesta.json>"); return
    d = os.getcwd()
    while d != "/" and not os.path.exists(os.path.join(d, "variables.json")): d = os.path.dirname(d)
    try:
        v = json.load(open(os.path.join(d, "variables.json")))
        r = json.load(open(sys.argv[1]))
        e, loc, uni, vals = X.leer(r, v["variables"])
        u, prob = X.dims(e, uni)
        obj = X.unidad(v["objetivo"]["unidad"])
        ok = all(abs(u[b]-obj[b]) < 1e-9 for b in X.BASES)
        print(f"unidades de la expresión: {X.fmt(u)}; objetivo {v['objetivo']['nombre']}: {X.fmt(obj)}; {'cuadran' if ok and not prob else 'NO cuadran'}")
        for p in prob: print("  problema:", p)
    except Exception as ex: print("error:", str(ex)[:300])
main()
