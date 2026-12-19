"""E5: fija e0 (línea base genérica) y e1 (testigo: forma verdadera reajustada) por problema, y prueba entradas inválidas."""
import json, os, sys, itertools, tempfile
import numpy as np, sympy as sp
from scipy.optimize import least_squares
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verificar as V
K = os.path.dirname(os.path.abspath(__file__)); E = V.E
for pid in sorted(os.listdir(f"{K}/problemas")):
    cfg = json.load(open(f"{K}/problemas/{pid}/config.json")); yn = cfg["objetivo"]
    vis = V.leecsv(f"{E}/problemas/{pid}/publico/datos.csv"); yv = vis.pop(yn)
    oc = V.leecsv(f"{K}/problemas/{pid}/oculto.csv"); yo = oc.pop(yn)
    names = list(vis)
    def feats(d):
        L = [np.log(np.maximum(d[n], 1e-300)) for n in names]
        F = [np.ones_like(L[0])] + L + [a*a for a in L] + [a*b for a, b in itertools.combinations(L, 2)]
        return np.stack(F, 1)
    c, *_ = np.linalg.lstsq(feats(vis), np.log(np.abs(yv)), rcond=None)
    e_base = V.err_rel(np.exp(feats(oc) @ c), yo)
    syms = {n: sp.Symbol(n) for n in names}; ex = sp.sympify(cfg["verdad"], locals=syms)
    fl = sorted(ex.atoms(sp.Float), key=float); ps = [sp.Symbol(f"p{i}") for i in range(len(fl))]
    ex2 = ex.subs(dict(zip(fl, ps))); f = sp.lambdify(ps + [syms[n] for n in names], ex2, "numpy")
    p0 = np.array([float(x) for x in fl])
    def res(p):
        with np.errstate(all="ignore"): r = (f(*p, *[vis[n] for n in names]) - yv)/np.abs(yv)
        return np.where(np.isfinite(r), r, 1e3)
    pf = least_squares(res, p0, x_scale=np.abs(p0)+1e-12).x if len(p0) else p0
    with np.errstate(all="ignore"): e_tes = V.err_rel(f(*pf, *[oc[n] for n in names])*np.ones(len(yo)), yo)
    e1 = max(e_tes, 0.002); e0 = max(e_base, 10*e1)
    cfg.update({"e0": e0, "e1": e1, "e_base": e_base, "e_testigo": e_tes}); json.dump(cfg, open(f"{K}/problemas/{pid}/config.json", "w"), ensure_ascii=False, indent=1)
    # comprobaciones
    td = tempfile.mkdtemp()
    def q_de(r):
        p = os.path.join(td, "r.json"); open(p, "w").write(r if isinstance(r, str) else json.dumps(r)); return V.calificar(p, pid)
    vt = {"expresion": cfg["verdad"]}
    r_true = q_de(vt); r_bad = [q_de(x) for x in ["no json", {"expresion": "__import__('os')"}, {"expresion": "1/0*" + names[0]}, {"x": 1}]]
    print(f"{pid} {cfg['peldano']}: e_base={e_base:.3g} e_testigo={e_tes:.3g} -> e0={e0:.3g} e1={e1:.3g} | verdad q={r_true['q']:.2f} rec={r_true.get('detalle',{}).get('recupera')} uni={r_true.get('detalle',{}).get('unidades_cuadran')} | inválidas: {[b['valido'] for b in r_bad]}")
