import json, os
import numpy as np
import networkx as nx
D = os.path.dirname(os.path.abspath(__file__))
PUB = '/mnt/project-files/mgt/pruebas/E3/problemas/G14/publico'

def main():
    seed = int(open(os.path.join(D, 'semilla.txt')).read().strip())
    rng = np.random.default_rng(seed)
    n = 45; R = 80
    p = dict(n=n, runs=R, p_log=0.75, jit=0.03, p_keep=0.6, frac_spur=0.18, sigma_dur=0.8,
             delta_mean=0.1, p_queue=0.15, s=0.45)
    G = nx.DiGraph(); G.add_nodes_from(range(n))
    for i in range(4, n):
        k = rng.choice([1, 2, 3], p=[0.45, 0.35, 0.20])
        lo = max(0, i - 12)
        cand = list(range(lo, i)); k = min(k, len(cand))
        for u in rng.choice(cand, size=k, replace=False):
            G.add_edge(int(u), i)
    G = nx.transitive_reduction(G)
    names = ['T%02d' % (j + 1) for j in rng.permutation(n)]  # nombres no revelan el orden
    nm = {i: names[i] for i in range(n)}
    base = rng.uniform(1, 6, n)
    rows = []
    for r in range(R):
        d = base * rng.lognormal(0, p['sigma_dur'], n)
        st = np.zeros(n); en = np.zeros(n)
        for v in range(n):  # índice = orden topológico
            pa = list(G.predecessors(v))
            t0 = max([en[u] for u in pa], default=0.0)
            dl = rng.exponential(p['delta_mean']) + (rng.uniform(0.5, 3) if rng.random() < p['p_queue'] else 0)
            st[v] = t0 + dl; en[v] = st[v] + d[v]
        for v in range(n):
            if rng.random() < p['p_log']:
                rows.append((r + 1, nm[v], st[v] + rng.normal(0, p['jit']), en[v] + rng.normal(0, p['jit'])))
    E = list(G.edges())
    man = [e for e in E if rng.random() < p['p_keep']]
    anc = {v: nx.ancestors(G, v) for v in range(n)}
    ns = int(round(p['frac_spur'] * len(E)))
    trans = [(u, v) for v in range(n) for u in anc[v] if not G.has_edge(u, v)]
    unrel = [(u, v) for u in range(n) for v in range(n) if u != v and abs(u - v) <= 6 and u not in anc[v] and v not in anc[u]]  # entradas viejas entre tareas cercanas
    sp1 = [trans[i] for i in rng.choice(len(trans), ns // 2, replace=False)]
    sp2 = [unrel[i] for i in rng.choice(len(unrel), ns - ns // 2, replace=False)]
    man = man + sp1 + sp2
    man = [man[i] for i in rng.permutation(len(man))]
    os.makedirs(PUB, exist_ok=True)
    rows.sort(key=lambda x: (x[0], x[2]))
    with open(os.path.join(PUB, 'ejecuciones.csv'), 'w') as f:
        f.write('corrida,tarea,inicio,fin\n'); [f.write('%d,%s,%.2f,%.2f\n' % rw) for rw in rows]
    with open(os.path.join(PUB, 'manifiesto.csv'), 'w') as f:
        f.write('requisito,tarea\n'); [f.write('%s,%s\n' % (nm[u], nm[v])) for u, v in man]
    with open(os.path.join(D, 'aristas_reales.csv'), 'w') as f:
        f.write('requisito,tarea\n'); [f.write('%s,%s\n' % (nm[u], nm[v])) for u, v in sorted(E)]
    p['n_aristas'] = len(E); p['n_manifiesto'] = len(man); p['n_espurias_transitivas'] = len(sp1); p['n_espurias_ajenas'] = len(sp2)
    json.dump(p, open(os.path.join(D, 'parametros.json'), 'w'), indent=1)
    open(os.path.join(PUB, 'enunciado.md'), 'w').write(ENUNCIADO.format(n=n, R=R, nm=len(man)))

ENUNCIADO = r'''# Problema G14 — El grafo de dependencias de una línea de montaje

Una línea de montaje automatizada ejecuta {n} tareas (`T01` … `T{n}`). Algunas tareas requieren que otras hayan **terminado** antes de empezar: si `X` es requisito directo de `Y`, escribimos la arista `X → Y`. El grafo verdadero es acíclico y **no tiene aristas redundantes**: ninguna arista `X → Y` está implicada por un camino más largo `X → … → Y`. Los nombres de las tareas no siguen ningún orden.

Hay dos fuentes, ambas parciales y con errores de distinto tipo:

- `ejecuciones.csv` (`corrida,tarea,inicio,fin`): bitácoras de {R} corridas completas de la línea. En cada corrida se ejecutan todas las tareas, pero **el registro es incompleto**: cada tarea aparece en la bitácora de una corrida con probabilidad ≈ 0,75, de forma independiente. Las duraciones de las tareas varían mucho de una corrida a otra. Los relojes tienen un error pequeño (≈ 0,03 unidades). El planificador tiene recursos de sobra: lanza cada tarea poco después de que termine su último requisito; ocasionalmente una tarea espera además unas unidades de tiempo en cola. Las tareas sin requisitos arrancan cerca de t = 0.
- `manifiesto.csv` (`requisito,tarea`): {nm} dependencias declaradas por el equipo de ingeniería. **Está incompleto** (falta una parte importante de las dependencias reales) y **contiene entradas erróneas** heredadas de versiones viejas de la línea.

## Tarea

Reconstruye el conjunto de aristas directas `requisito → tarea` del grafo verdadero.

## Respuesta

Archivo JSON con:

- `"aristas"`: lista de pares `["Txx", "Tyy"]` (requisito, tarea), con tareas existentes y distintas; como máximo 400. Los duplicados se ignoran.
- `"nota"`: texto de hasta 600 caracteres sobre cómo combinaste las fuentes. No se califica.

Ejemplo de forma (valores inventados): `{{"aristas": [["T07", "T19"], ["T19", "T03"]], "nota": "…"}}`

## Calificación

- `E = (FP + FN) / |aristas reales|`, con FP las aristas que entregas y no existen y FN las reales que no entregas; `q = exp(−E / 0,45)`.
- Se calcula también el F1 (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
'''

if __name__ == '__main__':
    main()
