import json, os, sys, tempfile, csv
from collections import defaultdict
import numpy as np
import networkx as nx
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from verificar import calificar
PUB = '/mnt/project-files/mgt/pruebas/E3/problemas/G14/publico'
runs = defaultdict(dict)
for r in csv.DictReader(open(os.path.join(PUB, 'ejecuciones.csv'))):
    runs[int(r['corrida'])][r['tarea']] = (float(r['inicio']), float(r['fin']))
man = [(r['requisito'], r['tarea']) for r in csv.DictReader(open(os.path.join(PUB, 'manifiesto.csv')))]
nodos = sorted({t for rr in runs.values() for t in rr} | {x for e in man for x in e})

def out(E):
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False)
    json.dump({'aristas': [list(e) for e in sorted(E)], 'nota': ''}, f); f.close(); return f.name

def stats(tol=0.12):
    viol = defaultdict(int); co = defaultdict(int); bind = defaultdict(int)
    for rr in runs.values():
        for v, (sv, ev) in rr.items():
            best, bu = None, None
            for u, (su, eu) in rr.items():
                if u == v: continue
                g = sv - eu
                co[(u, v)] += 1
                if g < -tol: viol[(u, v)] += 1
                elif best is None or g < best: best, bu = g, u
            if bu is not None and best < 0.6 and sv > 0.8:  # inicio pegado al fin de un requisito
                bind[(bu, v)] += 1
    return viol, co, bind

def reduce_(E):
    G = nx.DiGraph(); G.add_edges_from(E)
    if not nx.is_directed_acyclic_graph(G): return set(E)
    return set(nx.transitive_reduction(G).edges())

def binding_model(min_bind=2):
    viol, co, bind = stats()
    E = {e for e, c in bind.items() if c >= min_bind and viol[e] == 0}
    E |= {e for e in man if viol[e] == 0}
    return reduce_(E)

def testigo():
    # mecanismo verdadero: cada tarea arranca poco después del fin de su requisito más tardío
    viol, co, bind = stats()
    E = {e for e, c in bind.items() if c >= 2 and viol[e] == 0}
    E |= {e for e in man if viol[e] == 0}
    return reduce_(E)

def identificable():
    viol, co, bind = stats()
    E = {e for e, c in bind.items() if c >= 4 and viol[e] == 0}
    E |= {e for e in man if viol[e] == 0}
    return reduce_(E)

def flexible():
    # orden parcial observado (siempre antes, visto juntos >= 4 veces) + manifiesto no contradicho; reducción transitiva
    viol, co, bind = stats()
    E = {e for e, c in co.items() if c >= 4 and viol[e] == 0}
    E |= {e for e in man if viol[e] == 0}
    return reduce_(E)

def ingenua():
    return set(man)

if __name__ == '__main__':
    print('| referencia | q | error | tp | fp | fn |'); print('|---|---|---|---|---|---|')
    for n, fn in [('testigo', testigo), ('identificable', identificable), ('flexible', flexible), ('ingenua', ingenua)]:
        r = calificar(out(fn())); d = r['detalle']
        print('| %s | %.3f | %.3f | %d | %d | %d |' % (n, r['q'], r['valor'], d['tp'], d['fp'], d['fn']))
    for n, txt in [('no-json', 'x'), ('sin-lista', '{"aristas": 3}'), ('nodo-inexistente', '{"aristas": [["T01","T99"]]}')]:
        f = tempfile.NamedTemporaryFile('w', delete=False, suffix='.json'); f.write(txt); f.close()
        r = calificar(f.name); print('inválida %s: valido=%s q=%.2f | %s' % (n, r['valido'], r['q'], r['retro']))
