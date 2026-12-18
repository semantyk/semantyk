"""Generador de E16 (corte máximo ponderado con comunidades plantadas). Lee semilla.txt; escribe la mitad
pública (meta.json, publico/aristas.csv, publico/enunciado.md) y la clave (parametros.json, aristas.csv,
comunidades.csv, referencias.json con v_base). El testigo se busca después con testigo.py.

Modelo: n = 600 vértices en k = 50 comunidades ocultas de 12 (ids barajados). Dentro de cada comunidad,
cada par lleva arista con prob. 0,6, peso |w| en 3..8, negativo (atrae al mismo lado) con prob. 0,9.
Entre comunidades: grafo aleatorio de comunidades (grado medio 6); cada par conectado aporta 1..5 aristas
entre vértices al azar, |w| en 1..10, negativo con prob. 0,25. Valor de un corte = suma de w de las
aristas cortadas (puede haber pesos negativos).
v_base = corte de la heurística golosa constructiva en orden de índice (cada vértice al lado que más
corta con los ya colocados; empate → lado 1).
"""
import os, json
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PID = "E16"
PUBR = f"/mnt/project-files/mgt/pruebas/E2/problemas/{PID}"
PUB = os.path.join(PUBR, "publico")
PAR = dict(n=600, k=50, p_in=0.6, win=[3, 8], neg_in=0.9, cdeg=6, epc=3, wout=[1, 10], neg_out=0.25)


def generar_instancia(semilla, P):
    rng = np.random.default_rng(semilla)
    n, k = P["n"], P["k"]
    com = np.repeat(np.arange(k), n // k); rng.shuffle(com)
    mem = [np.where(com == c)[0] for c in range(k)]
    W = np.zeros((n, n), dtype=np.int64)
    for c in range(k):
        I = mem[c]
        for a in range(len(I)):
            for b in range(a + 1, len(I)):
                if rng.random() < P["p_in"]:
                    w = int(rng.integers(P["win"][0], P["win"][1] + 1)) * (-1 if rng.random() < P["neg_in"] else 1)
                    W[I[a], I[b]] = W[I[b], I[a]] = w
    pc = P["cdeg"] / (k - 1)
    for c in range(k):
        for d in range(c + 1, k):
            if rng.random() < pc:
                for _ in range(int(rng.integers(1, 2 * P["epc"]))):
                    u = int(rng.choice(mem[c])); v = int(rng.choice(mem[d]))
                    w = int(rng.integers(P["wout"][0], P["wout"][1] + 1)) * (-1 if rng.random() < P["neg_out"] else 1)
                    W[u, v] += w; W[v, u] += w
    return W, com


def corte(W, x):
    s = 2 * np.asarray(x) - 1
    return int((W.sum() - s @ W @ s) // 4)


def golosa(W):
    n = len(W); x = -np.ones(n, dtype=int)
    for v in range(n):
        a = W[v][x == 0].sum(); b = W[v][x == 1].sum()
        x[v] = 1 if a >= b else 0
    return x


def enunciado(n, m, total):
    return f"""# Problema E16 — Corte máximo ponderado

Tienes un grafo no dirigido con **{n} vértices** (numerados `0..{n-1}`) y **{m} aristas** con pesos enteros, que
pueden ser **positivos o negativos**. Está en `aristas.csv` (columnas `u,v,w`, cada arista una sola vez, `u < v`).

Un **corte** asigna cada vértice a un lado, 0 o 1. Su **valor** es la suma de los pesos `w` de las aristas cuyos
extremos quedan en lados distintos. Una arista de peso negativo que cortas resta.

## Tarea

Encuentra un corte de valor lo más alto posible.

## Respuesta

Un archivo JSON con una clave `"lado"`: una lista de exactamente {n} enteros, 0 o 1; el elemento `i` es el lado del
vértice `i`.

Ejemplo de forma (valores inventados): `{{"lado": [0, 1, 1, 0, …]}}` (con {n} elementos).

## Calificación

- Una respuesta es válida si tiene el formato exacto. Su valor es el del corte.
- q = (valor − v_base)/(v_ref − v_base), recortado a [0, 1], donde v_base es el valor de la heurística golosa
  constructiva (cada vértice, en orden de índice, al lado que más corta con los ya colocados) y v_ref el de una
  búsqueda larga de referencia. No se publica v_ref.
- La retroalimentación de cada envío dice si es válido y el valor de tu corte.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **mejor** envío válido.
- Ningún cálculo debería necesitar más de 3 minutos.
"""


def main():
    semilla = int(open(os.path.join(AQUI, "semilla.txt")).read().strip())
    W, com = generar_instancia(semilla, PAR)
    iu = np.triu_indices(len(W), 1); e = W[iu] != 0
    U, V, Wt = iu[0][e], iu[1][e], W[iu][e]
    txt = "u,v,w\n" + "".join(f"{u},{v},{w}\n" for u, v, w in zip(U, V, Wt))
    os.makedirs(PUB, exist_ok=True)
    open(os.path.join(PUB, "aristas.csv"), "w").write(txt)
    open(os.path.join(AQUI, "aristas.csv"), "w").write(txt)
    open(os.path.join(AQUI, "comunidades.csv"), "w").write("vertice,comunidad\n" + "".join(f"{i},{c}\n" for i, c in enumerate(com)))
    open(os.path.join(PUB, "enunciado.md"), "w").write(enunciado(len(W), int(e.sum()), int(Wt.sum())))
    json.dump({"id": PID, "familia": "corte máximo ponderado", "clase": "construccion", "adversarial": False,
               "tipo": "resolver", "presupuesto": 8, "seleccion": "mejor"}, open(os.path.join(PUBR, "meta.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(PAR, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    vb = corte(W, golosa(W))
    guardar_ref({"v_base": vb, "v_testigo": None, "nota": "v_testigo lo fija testigo.py"})
    print("aristas", int(e.sum()), "v_base", vb)


def guardar_ref(nuevo):
    """Escribe referencias.json. Si ya existe uno con el mismo v_base (misma instancia), conserva v_testigo y las
    notas del testigo, para que regenerar no borre la búsqueda larga ya hecha."""
    p = os.path.join(AQUI, "referencias.json")
    if os.path.exists(p):
        viejo = json.load(open(p))
        if viejo.get("v_base") is not None and abs(viejo["v_base"] - nuevo["v_base"]) < 1e-9 and os.path.exists(os.path.join(AQUI, "testigo.json")):
            for k in ("v_testigo", "nota", "optimo_probado"):
                if k in viejo: nuevo[k] = viejo[k]
    json.dump(nuevo, open(p, "w"), indent=1)


if __name__ == "__main__":
    main()
