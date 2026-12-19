"""Generador de E19 (coloración de un grafo geométrico con pares obligatoriamente distintos). Lee semilla.txt;
escribe meta.json, publico/{puntos.csv,aristas.csv,distintos.csv,enunciado.md} y la clave (parametros.json,
copias, referencias.json con v_base). El testigo se busca después con testigo.py.

Modelo: n puntos uniformes en [0, 1]²; arista si la distancia es ≤ radio (radio fijado por grado medio).
Además m_extra pares no adyacentes al azar deben llevar colores distintos. Valor = número de colores usados.
v_base = primer ajuste (cada vértice, en orden de índice, el menor color libre).
"""
import os, json
import numpy as np
from col import vecinos, primer_ajuste

AQUI = os.path.dirname(os.path.abspath(__file__))
PID = "E19"
PUBR = f"/mnt/project-files/mgt/pruebas/E2/problemas/{PID}"
PUB = os.path.join(PUBR, "publico")
PAR = dict(n=250, grado=30, m_extra=6000)


def instancia(semilla, P):
    rng = np.random.default_rng(semilla); n = P["n"]
    X = rng.random((n, 2)); radio = float(np.sqrt(P["grado"] / (n * np.pi)))
    D = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))
    I, J = np.where(np.triu(D <= radio, 1)); E = set(zip(I.tolist(), J.tolist()))
    extra = set()
    while len(extra) < P["m_extra"]:
        a, b = sorted(rng.choice(n, 2, replace=False).tolist())
        if (a, b) not in E: extra.add((a, b))
    return np.round(X, 6), radio, sorted(E), sorted(extra)


def escribir(dirr, X, E, F):
    open(os.path.join(dirr, "puntos.csv"), "w").write("vertice,x,y\n" + "".join(f"{i},{x:.6f},{y:.6f}\n" for i, (x, y) in enumerate(X)))
    open(os.path.join(dirr, "aristas.csv"), "w").write("u,v\n" + "".join(f"{a},{b}\n" for a, b in E))
    open(os.path.join(dirr, "distintos.csv"), "w").write("u,v\n" + "".join(f"{a},{b}\n" for a, b in F))


def leer(dirr):
    E = np.loadtxt(os.path.join(dirr, "aristas.csv"), delimiter=",", skiprows=1, dtype=int)
    F = np.loadtxt(os.path.join(dirr, "distintos.csv"), delimiter=",", skiprows=1, dtype=int)
    n = len(open(os.path.join(dirr, "puntos.csv")).read().strip().splitlines()) - 1
    return n, E, F


def enunciado(n, radio, mE, mF):
    return f"""# Problema E19 — Colorear un grafo geométrico con pares que deben diferir

`puntos.csv` da {n} vértices (numerados `0..{n-1}`) como puntos del cuadrado unitario. Dos vértices son **vecinos**
si su distancia es ≤ {radio:.6f}; la lista explícita de los {mE} pares vecinos está en `aristas.csv` (manda esta lista).
Además, `distintos.csv` da {mF} pares de vértices **no vecinos** que también deben llevar colores distintos.

## Tarea

Asigna a cada vértice un color (un entero ≥ 0) de modo que los extremos de cada par de `aristas.csv` y de cada par de
`distintos.csv` tengan colores distintos, usando el **menor número de colores** posible.

## Respuesta

Un archivo JSON con una clave `"color"`: lista de exactamente {n} enteros entre 0 y {n-1}; el elemento `i` es el color
del vértice `i`.

Ejemplo de forma (valores inventados): `{{"color": [0, 3, 1, 0, …]}}` (con {n} elementos).

## Calificación

- Una respuesta con algún par en conflicto (mismo color) es **inválida** (q = 0).
- Valor = número de colores distintos usados. q = (v_base − valor)/(v_base − v_ref), recortado a [0, 1], donde
  v_base es el valor del primer ajuste (cada vértice, en orden de índice, toma el menor color que no use ninguno de
  sus vecinos ni de sus pares obligados ya coloreados) y v_ref el de una búsqueda larga de referencia. No se publica v_ref.
- La retroalimentación dice si la respuesta es válida (o cuántos conflictos tiene) y su número de colores.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **mejor** envío válido.
- Ningún cálculo debería necesitar más de 3 minutos.
"""


def main():
    semilla = int(open(os.path.join(AQUI, "semilla.txt")).read().strip())
    X, radio, E, F = instancia(semilla, PAR)
    os.makedirs(PUB, exist_ok=True); escribir(PUB, X, E, F); escribir(AQUI, X, E, F)
    open(os.path.join(PUB, "enunciado.md"), "w").write(enunciado(PAR["n"], radio, len(E), len(F)))
    json.dump({"id": PID, "familia": "coloración con restricciones extra", "clase": "construccion", "adversarial": False,
               "tipo": "resolver", "presupuesto": 8, "seleccion": "mejor"}, open(os.path.join(PUBR, "meta.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(dict(PAR, radio=radio), open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    N = vecinos(PAR["n"], E + F)
    vb = len(set(primer_ajuste(N, range(PAR["n"])).tolist()))
    guardar_ref({"v_base": vb, "v_testigo": None})
    print("aristas", len(E), "extra", len(F), "v_base", vb)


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
