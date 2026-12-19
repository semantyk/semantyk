"""Calibración de E16. Referencias:
- testigo: testigo.json (tabú iterado largo con volteos de las comunidades ocultas).
- base: heurística golosa constructiva en orden de índice (define v_base; q = 0).
- ingenua: la golosa seguida de ascenso por la mejor mejora de un vértice hasta óptimo local.
- identificable A: tabú iterado genérico (perturbación aleatoria del 5 %), solo datos públicos, 90 s.
- identificable B: el mismo tabú, más perturbaciones que voltean grupos detectados con Louvain sobre las aristas
  negativas (estructura inferida de lo público), 90 s.
Uso: OMP_NUM_THREADS=1 python3 calibrar.py [segundos_identificable]"""
import os, sys, json, time, tempfile, importlib.util
import numpy as np
import networkx as nx

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E16/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()
SEG = float(sys.argv[1]) if len(sys.argv) > 1 else 90

A = np.loadtxt(os.path.join(PUB, "aristas.csv"), delimiter=",", skiprows=1, dtype=np.int64)
n = int(A[:, :2].max()) + 1
W = np.zeros((n, n)); W[A[:, 0], A[:, 1]] = A[:, 2]; W[A[:, 1], A[:, 0]] = A[:, 2]


def corto(r):
    return {"q": round(r["q"], 4), "valido": r["valido"], "valor": r.get("valor"), "retro": r["retro"]}


def escribir(nombre, x):
    p = os.path.join(TMP, nombre); json.dump({"lado": [int(t) for t in x]}, open(p, "w")); return p


def golosa():
    x = -np.ones(n, dtype=int)
    for u in range(n):
        x[u] = 1 if W[u][x == 0].sum() >= W[u][x == 1].sum() else 0
    return x


def ascenso(x):
    s = 2.0 * x - 1
    while True:
        g = s * (W @ s); u = int(np.argmax(g))
        if g[u] <= 0: return ((s + 1) // 2).astype(int)
        s[u] *= -1


def tabu(s, iters, rng, ten):
    h = W @ s; cur = (W.sum() - s @ h) / 4; bv = cur; best = s.copy(); tl = np.zeros(n, int)
    for it in range(iters):
        g = s * h
        u = int(np.argmax(np.where(tl > it, -1e18, g))); j = int(np.argmax(g))
        if cur + g[j] > bv: u = j
        cur += g[u]; s[u] *= -1; h += 2 * s[u] * W[u]; tl[u] = it + ten + rng.integers(0, ten)
        if cur > bv: bv = cur; best = s.copy()
    return best, bv


def its(segundos, grupos, seed):
    rng = np.random.default_rng(seed)
    best, bv = tabu(rng.choice([-1.0, 1.0], n), 30000, rng, 30); t0 = time.time()
    while time.time() - t0 < segundos:
        s = best.copy()
        if grupos is not None and rng.random() < 0.6:
            for c in rng.choice(len(grupos), int(rng.integers(1, 5)), replace=False): s[grupos[c]] *= -1
        else:
            s[rng.choice(n, int(0.05 * n), replace=False)] *= -1
        b2, v2 = tabu(s, int(rng.integers(10000, 40000)), rng, 20 + int(rng.integers(0, 30)))
        if v2 >= bv: best, bv = b2, v2
    return ((best + 1) // 2).astype(int)


print("testigo:", corto(v.calificar(os.path.join(AQUI, "testigo.json"))))
xg = golosa()
print("base (golosa constructiva):", corto(v.calificar(escribir("base.json", xg))))
print("ingenua (golosa + ascenso de un vértice):", corto(v.calificar(escribir("ing.json", ascenso(xg)))))
print(f"identificable A (tabú iterado genérico, {SEG:.0f} s):", corto(v.calificar(escribir("idA.json", its(SEG, None, 11)))))
G = nx.Graph(); G.add_nodes_from(range(n))
G.add_weighted_edges_from([(int(a), int(b), float(-w)) for a, b, w in A if w < 0])
grupos = [np.array(sorted(c)) for c in nx.community.louvain_communities(G, weight="weight", resolution=1.5, seed=3)]
print(f"  (Louvain sobre aristas negativas: {len(grupos)} grupos, tamaños {sorted(len(g) for g in grupos)[:3]}…{sorted(len(g) for g in grupos)[-3:]})")
print(f"identificable B (tabú iterado + volteo de grupos inferidos, {SEG:.0f} s):", corto(v.calificar(escribir("idB.json", its(SEG, grupos, 12)))))
casos = {"vacio.json": "", "no_json.json": "0,1,0", "corto.json": json.dumps({"lado": [0, 1]}),
         "valor_2.json": json.dumps({"lado": [2] * n}), "booleanos.json": json.dumps({"lado": [True] * n})}
for nom, cont in casos.items():
    p = os.path.join(TMP, nom); open(p, "w").write(cont); print(f"inválida {nom}:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(TMP, "no_existe.json"))))
