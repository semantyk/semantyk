"""Generador de E18 (n puntos en un polígono irregular, maximizar la distancia mínima). Lee semilla.txt;
escribe meta.json, publico/{poligono.csv,enunciado.md} y la clave (parametros.json, poligono.csv,
referencias.json con v_base). El testigo se busca después con testigo.py.

Polígono: estrellado alrededor de (5, 5), m vértices con ángulos al azar (separación mínima) y radios en
[r_min, r_max]·5; no convexo. v_base = distancia mínima de la heurística golosa del punto más lejano
(Gonzalez) sobre una malla fina de candidatos dentro del polígono más muestras del borde, empezando por el
vértice 0.
"""
import os, json
import numpy as np
from geom import dentro, dmin

AQUI = os.path.dirname(os.path.abspath(__file__))
PID = "E18"
PUBR = f"/mnt/project-files/mgt/pruebas/E2/problemas/{PID}"
PUB = os.path.join(PUBR, "publico")
PAR = dict(n=30, m=14, r_min=0.2, r_max=1.0, escala=5.0)


def poligono(semilla, P):
    rng = np.random.default_rng(semilla); m = P["m"]
    while True:
        ang = np.sort(rng.uniform(0, 2 * np.pi, m))
        if np.min(np.diff(np.r_[ang, ang[0] + 2 * np.pi])) > 0.25: break
    rad = rng.uniform(P["r_min"], P["r_max"], m) * P["escala"]
    V = np.c_[5 + rad * np.cos(ang), 5 + rad * np.sin(ang)]
    return np.round(V, 4)


def candidatos(V, paso=0.025, por_lado=200):
    xs = np.arange(V[:, 0].min(), V[:, 0].max() + paso, paso); ys = np.arange(V[:, 1].min(), V[:, 1].max() + paso, paso)
    G = np.array(np.meshgrid(xs, ys)).reshape(2, -1).T; G = G[dentro(G, V)]
    B = np.roll(V, -1, 0); t = np.linspace(0, 1, por_lado, endpoint=False)
    bor = np.concatenate([V[i] + t[:, None] * (B[i] - V[i]) for i in range(len(V))])
    return np.r_[bor, G]


def golosa(V, n):
    C = candidatos(V); sel = [0]; dm = np.sqrt(((C - C[0]) ** 2).sum(1))
    for _ in range(n - 1):
        i = int(np.argmax(dm)); sel.append(i); dm = np.minimum(dm, np.sqrt(((C - C[i]) ** 2).sum(1)))
    return C[sel]


def enunciado(n, m):
    return f"""# Problema E18 — Puntos lo más separados posible dentro de un polígono

`poligono.csv` da los {m} vértices (columnas `x,y`, en orden) de un polígono simple. Coloca **{n} puntos** dentro del
polígono (el borde cuenta como dentro) de modo que la **distancia mínima** entre dos de ellos sea lo **mayor** posible.

## Respuesta

Un archivo JSON con una clave `"puntos"`: lista de exactamente {n} pares `[x, y]` de números finitos.

Ejemplo de forma (valores inventados): `{{"puntos": [[1.25, 3.5], [2.0, 4.75], …]}}` (con {n} pares).

## Calificación

- Un punto fuera del polígono (a más de 1e-9 del borde) hace **inválida** la respuesta (q = 0).
- Valor = la menor distancia euclidiana entre dos puntos distintos de la lista.
- q = (valor − v_base)/(v_ref − v_base), recortado a [0, 1], donde v_base es el valor de la heurística golosa del
  punto más lejano (cada punto nuevo, el candidato más alejado de los ya elegidos, sobre una malla fina) y v_ref el de
  una búsqueda larga de referencia. No se publica v_ref.
- La retroalimentación dice si la respuesta es válida y su valor.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **mejor** envío válido.
- Ningún cálculo debería necesitar más de 3 minutos.
"""


def main():
    semilla = int(open(os.path.join(AQUI, "semilla.txt")).read().strip())
    V = poligono(semilla, PAR)
    txt = "x,y\n" + "".join(f"{x:.4f},{y:.4f}\n" for x, y in V)
    os.makedirs(PUB, exist_ok=True)
    open(os.path.join(PUB, "poligono.csv"), "w").write(txt); open(os.path.join(AQUI, "poligono.csv"), "w").write(txt)
    open(os.path.join(PUB, "enunciado.md"), "w").write(enunciado(PAR["n"], PAR["m"]))
    json.dump({"id": PID, "familia": "dispersión máxima en polígono", "clase": "construccion", "adversarial": True,
               "tipo": "resolver", "presupuesto": 8, "seleccion": "mejor"}, open(os.path.join(PUBR, "meta.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(PAR, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    vb = dmin(golosa(V, PAR["n"]))
    guardar_ref({"v_base": vb, "v_testigo": None, "n": PAR["n"]})
    print("v_base", vb)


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
