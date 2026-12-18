"""Calibración de E15.

- testigo: clasificador bayesiano con el modelo y los parámetros verdaderos (define F1_ref).
- identificable (solo público): (1) la vista limpia es aquella cuyas aristas tienen más vecinos comunes
  en la otra vista; (2) comunidades por Louvain sobre la vista limpia; (3) EM sobre todos los pares:
  red verdadera ~ bloques con corrección de grado; vista limpia = adelgazamiento con tasa a; vista ruidosa
  = adelgazamiento con tasa b + falsas con prob. exp(α)(k_u k_v)^γ (α, γ por regresión logística ponderada);
  (4) umbral que maximiza el F1 esperado.
- ingenua: unión de las vistas (todo candidato observado en alguna vista es arista).
- ingenua 2: confiar en una sola vista (la más grande).
"""
import os, tempfile, importlib.util, json
import numpy as np
import pandas as pd
import networkx as nx
from scipy.optimize import minimize

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E15/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()

V = [pd.read_csv(os.path.join(PUB, f"vista_{k}.csv")) for k in (1, 2)]
C = pd.read_csv(os.path.join(PUB, "candidatos.csv"))
nodos = sorted(set(pd.concat([V[0].u, V[0].v, V[1].u, V[1].v, C.u, C.v])))
ix = {s: i for i, s in enumerate(nodos)}; n = len(nodos)
iu = np.triu_indices(n, 1)
pos = -np.ones((n, n), dtype=np.int64); pos[iu] = np.arange(len(iu[0])); pos = np.maximum(pos, pos.T)
obs = []
for d in V:
    m = np.zeros(len(iu[0]), bool); m[pos[d.u.map(ix).values, d.v.map(ix).values]] = True; obs.append(m)
cand = pos[C.u.map(ix).values, C.v.map(ix).values]


def adj(m):
    A = np.zeros((n, n)); A[iu[0][m], iu[1][m]] = 1; return A + A.T


def f1_optimo_pred(post):
    orden = np.argsort(-post); ps = post[orden]
    f1e = 2 * np.cumsum(ps) / (np.arange(1, len(ps) + 1) + ps.sum())
    i = int(np.argmax(f1e)); pred = np.zeros(len(post), bool); pred[orden[:i + 1]] = True
    return pred


def escribir(nombre, mask):
    p = os.path.join(TMP, nombre)
    with open(p, "w") as fh:
        fh.write("u,v\n" + "".join(f"{u},{w}\n" for u, w, s in zip(C.u, C.v, mask) if s))
    return p


def identificable():
    A0, A1 = adj(obs[0]), adj(obs[1])
    cn01 = (A0 @ A1)[iu]
    emb = [(cn01[obs[0]] > 0).mean(), (cn01[obs[1]] > 0).mean()]
    limpia = int(np.argmax(emb)); ruid = 1 - limpia
    L, R = obs[limpia], obs[ruid]
    G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(zip(iu[0][L], iu[1][L]))
    com = nx.community.louvain_communities(G, seed=1, resolution=1.0)
    g = np.zeros(n, int)
    for c, s in enumerate(com):
        for u in s: g[u] = c
    K = len(com)
    r = np.where(L, 1.0, np.where(R, 0.5, 0.002))
    gu, gv = g[iu[0]], g[iu[1]]
    a, b = 0.5, 0.85
    for it in range(40):
        k = np.zeros(n); np.add.at(k, iu[0], r); np.add.at(k, iu[1], r)
        kap = np.bincount(g, weights=k, minlength=K)
        m = np.zeros((K, K)); np.add.at(m, (gu, gv), r); m = m + m.T - np.diag(np.diag(m))
        om = m / np.maximum(np.outer(kap, kap), 1e-9)
        om[np.diag_indices(K)] *= 2
        P = np.clip(k[iu[0]] * k[iu[1]] * om[gu, gv], 1e-7, 0.999)
        a = L.sum() / r.sum()
        b = (r * R).sum() / r.sum()
        lk = np.log(np.maximum(k[iu[0]] * k[iu[1]], 1e-6)); wf = 1 - r

        def nll(th):
            z = np.clip(th[0] + th[1] * lk, -30, 0)
            f = np.exp(z)
            return -(wf * (R * z + (1 - R) * np.log1p(-np.minimum(f, 0.999999)))).sum()

        th = minimize(nll, x0=[-8.0, 1.0], method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-3, "maxiter": 400}).x
        f = np.minimum(np.exp(th[0] + th[1] * lk), 0.999)
        l1 = np.where(L, a, 1 - a) * np.where(R, b, 1 - b)
        l0 = np.where(L, 0.0, 1.0) * np.where(R, f, 1 - f)
        r_new = P * l1 / np.maximum(P * l1 + (1 - P) * l0, 1e-300)
        if np.abs(r_new - r).max() < 1e-5:
            r = r_new; break
        r = r_new
    post = r[cand]
    return f1_optimo_pred(post), {"vista_limpia": limpia + 1, "tasa_limpia": round(float(a), 3), "tasa_ruidosa": round(float(b), 3),
                                  "gamma": round(float(th[1]), 3), "comunidades": K, "iter": it + 1}


def corto(res):
    d = {k: (round(res[k], 4) if k == "q" else res[k]) for k in ("q", "valido", "resuelto")}
    if "detalle" in res:
        d.update({k: round(res["detalle"][k], 3) for k in ("f1", "precision", "exhaustividad")})
    return d


if __name__ == "__main__":
    pid, diag = identificable()
    print("diagnóstico identificable:", diag, "F1_ref:", round(json.load(open(os.path.join(AQUI, "referencia.json")))["f1_ref"], 4))
    union = obs[0][cand] | obs[1][cand]
    grande = int(np.argmax([o.sum() for o in obs]))
    print("| referencia | q |\n|---|---|")
    print("| testigo (bayes con modelo verdadero) |", corto(v.calificar(os.path.join(AQUI, "testigo.csv"))), "|")
    print("| identificable (EM bloques + adelgazamiento + falsas por grado) |", corto(v.calificar(escribir("id.csv", pid))), "|")
    print("| ingenua (unión de vistas) |", corto(v.calificar(escribir("un.csv", union))), "|")
    print("| ingenua 2 (solo la vista más grande) |", corto(v.calificar(escribir("gr.csv", obs[grande][cand]))), "|")
    casos = {"vacio.csv": "", "encabezado.csv": "a,b\nn001,n002\n", "no_cand.csv": "u,v\nzzz,yyy\n",
             "repetido.csv": f"u,v\n{C.u[0]},{C.v[0]}\n{C.v[0]},{C.u[0]}\n"}
    for nom, cont in casos.items():
        p = os.path.join(TMP, nom); open(p, "w").write(cont)
        r = v.calificar(p); print(f"inválida {nom}:", corto(r), r["retro"])
    print("inexistente:", corto(v.calificar(os.path.join(TMP, "no.csv"))))
