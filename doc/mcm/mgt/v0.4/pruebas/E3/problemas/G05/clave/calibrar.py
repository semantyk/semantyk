#!/usr/bin/env python3
import json, os, sys, tempfile, numpy as np
from scipy.optimize import least_squares
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K)
import verificar, generar
PUB = generar.PUB
Tl, gl = np.loadtxt(os.path.join(PUB, "laboratorio.csv"), delimiter=",", skiprows=1).T
E = np.loadtxt(os.path.join(PUB, "estanques.csv"), delimiter=",", skiprows=1, usecols=(1, 2, 3))
mu, amp, gc = E.T
Q = [l.strip().split(",") for l in open(os.path.join(PUB, "consultas.csv")).readlines()[1:]]
ids = [q[0] for q in Q]; ind = np.array([q[1] == "individual" for q in Q])
xq = np.array([float(q[2]) for q in Q]); aq = np.array([float(q[3]) if q[3] else 0.0 for q in Q])
P = json.load(open(os.path.join(K, "parametros.json")))

def resp(y, sd):
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump({"y": dict(zip(ids, map(float, y))), "sd": dict(zip(ids, map(float, np.broadcast_to(sd, len(ids))))), "nota": "ref"}, f); f.close()
    return verificar.calificar(f.name)

def pred(a, b, c): return np.where(ind, generar.f_ind(xq, a, b), generar.f_campo(xq, aq, a, b, c))
testigo = pred(P["a"], P["b"], P["c"])
# identificable: misma ley individual en laboratorio y, promediada sobre el ciclo, en campo con eficiencia comun c
def res(p):
    la, b, lc = p
    return np.r_[(np.log(generar.f_ind(Tl, np.exp(la), b)) - np.log(gl))/0.15,
                 (np.log(generar.f_campo(mu, amp, np.exp(la), b, np.exp(lc))) - np.log(gc))/0.04]
o = least_squares(res, [np.log(0.3), 0.08, np.log(0.7)])
ident = pred(np.exp(o.x[0]), o.x[1], np.exp(o.x[2]))
# flexible: individuos = log-lineal de laboratorio; estanques = superficie cuadratica en (mu, amp) sobre log tasa
pl = np.polyfit(Tl, np.log(gl), 1)
X = lambda m, a_: np.c_[np.ones_like(m), m, a_, m*m, a_*a_, m*a_]
w = np.linalg.lstsq(X(mu, amp), np.log(gc), rcond=None)[0]
flex = np.where(ind, np.exp(np.polyval(pl, xq)), np.exp(X(xq, aq) @ w))
# flexible 2: individuos con pendiente de campo (log-lineal en mu y amp) y nivel de laboratorio
w2 = np.linalg.lstsq(np.c_[np.ones_like(mu), mu, amp], np.log(gc), rcond=None)[0]
lev = np.mean(np.log(gl) - w2[1]*Tl)
flex2 = np.where(ind, np.exp(lev + w2[1]*xq), np.exp(np.c_[np.ones_like(xq), xq, aq] @ w2))
# ingenua: una sola fuente (campo), log-lineal en la temperatura media, para todo
pn = np.polyfit(mu, np.log(gc), 1)
naive = np.exp(np.polyval(pn, xq))
print(f"{'referencia':14s} q")
for n, y in [("testigo", testigo), ("identificable", ident), ("flexible", flex2), ("flexible_cuad", flex), ("ingenua", naive)]:
    r = resp(y, 0.1*np.abs(y)); print(f"{n:14s} {r['q']:.3f}  e={r['valor']:.3f}  crps={r['detalle']['crps']:.3f}")
print("ajuste", np.exp(o.x[0]), o.x[1], np.exp(o.x[2]), "real", P)
for bad in ['{"y": {}}', 'no json', json.dumps({"y": {i: 1 for i in ids}, "sd": {i: 0 for i in ids}})]:
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False); f.write(bad); f.close()
    r = verificar.calificar(f.name); print("invalida:", r["valido"], r["q"], r["retro"])
# informativo: ajuste conjunto sin el efecto de la oscilacion (desigualdad de Jensen)
def res2(p):
    la, b, lc = p
    return np.r_[(la + b*(Tl-20) - np.log(gl))/0.15, (la + lc + b*(mu-20) - np.log(gc))/0.04]
o2 = least_squares(res2, [np.log(0.3), 0.08, np.log(0.7)])
a2, b2, c2_ = np.exp(o2.x[0]), o2.x[1], np.exp(o2.x[2])
semi = np.where(ind, generar.f_ind(xq, a2, b2), c2_*a2*np.exp(b2*(xq-20)))
print("info: conjunto sin oscilacion ->", round(resp(semi, 0.1*semi)["q"], 3))
