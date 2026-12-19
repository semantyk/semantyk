"""Calibración de E19. Referencias:
- testigo: testigo.json (TabuCol largo, 4 procesos, varias rondas; SAT para k − 1).
- base: primer ajuste en orden de índice (define v_base; q = 0).
- ingenua: golosa de mayor grado primero (Welsh-Powell; la estrategia por omisión de networkx.greedy_color).
- golosa DSATUR (referencia adicional).
- identificable: TabuCol desde DSATUR bajando k, solo datos públicos, 90 s.
Uso: python3 calibrar.py [segundos_identificable]"""
import os, sys, json, tempfile, importlib.util
import numpy as np
import networkx as nx
from col import vecinos, primer_ajuste, dsatur, reducir
from generar import leer

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E19/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp(); SEG = float(sys.argv[1]) if len(sys.argv) > 1 else 90
n, E, F = leer(PUB); P = [tuple(map(int, x)) for x in E] + [tuple(map(int, x)) for x in F]; N = vecinos(n, P)


def corto(x):
    return {"q": round(x["q"], 4), "valido": x["valido"], "valor": x.get("valor"), "retro": x["retro"]}


def escribir(nom, c):
    p = os.path.join(TMP, nom); json.dump({"color": [int(t) for t in c]}, open(p, "w")); return p


G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(P)
print("cota inferior (clique máxima):", max(len(q) for q in nx.find_cliques(G)), "| óptimo probado:", json.load(open(os.path.join(AQUI, "referencias.json"))).get("optimo_probado", False))
print("testigo:", corto(v.calificar(os.path.join(AQUI, "testigo.json"))))
print("base (primer ajuste en orden de índice):", corto(v.calificar(escribir("base.json", primer_ajuste(N, range(n))))))
wp = nx.greedy_color(G); print("ingenua (golosa mayor grado primero, nx.greedy_color):", corto(v.calificar(escribir("wp.json", [wp[i] for i in range(n)]))))
c = dsatur(N); print("golosa DSATUR:", corto(v.calificar(escribir("ds.json", c))))
m = reducir(N, c, SEG, np.random.default_rng(3)); print(f"identificable (TabuCol, {SEG:.0f} s):", corto(v.calificar(escribir("id.json", m))))
T = json.load(open(os.path.join(AQUI, "testigo.json")))["color"]
casos = {"vacio.json": "", "todo_cero.json": json.dumps({"color": [0] * n}), "corto.json": json.dumps({"color": T[:-1]}),
         "fuera_rango.json": json.dumps({"color": [n] * n}), "flotantes.json": json.dumps({"color": [float(t) for t in T]})}
for nom, cc in casos.items():
    p = os.path.join(TMP, nom); open(p, "w").write(cc); print(f"inválida {nom}:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(TMP, "x.json"))))
