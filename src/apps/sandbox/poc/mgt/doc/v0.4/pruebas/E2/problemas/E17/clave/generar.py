"""Generador de E17 (programación de proyecto con recursos limitados, RCPSP). Lee semilla.txt; escribe
meta.json, publico/{tareas.csv,recursos.csv,enunciado.md} y la clave (parametros.json, copia de los datos,
referencias.json con v_base). El testigo se busca después con testigo.py.

Modelo: n tareas con duraciones 1..10; K = 4 recursos renovables de capacidad 10..16; cada tarea usa cada
recurso con prob. 0,8, en cantidad 1..⌊0,5·capacidad⌋. Precedencias: en un orden topológico oculto, cada
tarea tiene 1..2 sucesoras entre las 60 siguientes; las etiquetas se barajan.
v_base = duración total del esquema serial (SGS) con la lista de menor índice disponible primero.
"""
import os, json
import numpy as np
from rcpsp import sgs, duracion, orden_prioridad

AQUI = os.path.dirname(os.path.abspath(__file__))
PID = "E17"
PUBR = f"/mnt/project-files/mgt/pruebas/E2/problemas/{PID}"
PUB = os.path.join(PUBR, "publico")
PAR = dict(n=80, K=4, cap=[10, 16], dur=[1, 10], preq=0.8, rfrac=0.5, nsucc=[1, 2], ventana=60)


def generar_instancia(semilla, P):
    rng = np.random.default_rng(semilla); n, K = P["n"], P["K"]
    d = rng.integers(P["dur"][0], P["dur"][1] + 1, n)
    R = rng.integers(P["cap"][0], P["cap"][1] + 1, K)
    r = np.zeros((n, K), dtype=np.int64)
    for j in range(n):
        for k in range(K):
            if rng.random() < P["preq"]: r[j, k] = rng.integers(1, int(R[k] * P["rfrac"]) + 1)
    suc = [set() for _ in range(n)]
    for j in range(n - 1):
        cand = np.arange(j + 1, min(n, j + 1 + P["ventana"]))
        m = int(rng.integers(P["nsucc"][0], P["nsucc"][1] + 1))
        for s in rng.choice(cand, min(m, len(cand)), replace=False): suc[j].add(int(s))
    perm = rng.permutation(n)
    d2 = np.zeros(n, dtype=np.int64); r2 = np.zeros((n, K), dtype=np.int64); pred = [[] for _ in range(n)]
    for j in range(n):
        d2[perm[j]] = d[j]; r2[perm[j]] = r[j]
        for s in suc[j]: pred[perm[s]].append(int(perm[j]))
    return d2, r2, R, [sorted(p) for p in pred]


def escribir(dirr, d, r, R, pred):
    K = len(R)
    with open(os.path.join(dirr, "tareas.csv"), "w") as fh:
        fh.write("tarea,duracion," + ",".join(f"r{k+1}" for k in range(K)) + ",predecesoras\n")
        for j in range(len(d)):
            fh.write(f"{j},{d[j]}," + ",".join(str(x) for x in r[j]) + "," + ";".join(map(str, pred[j])) + "\n")
    with open(os.path.join(dirr, "recursos.csv"), "w") as fh:
        fh.write("recurso,capacidad\n" + "".join(f"r{k+1},{R[k]}\n" for k in range(K)))


def leer(dirr):
    import csv
    filas = list(csv.DictReader(open(os.path.join(dirr, "tareas.csv"))))
    caps = list(csv.DictReader(open(os.path.join(dirr, "recursos.csv"))))
    K = len(caps); R = np.array([int(c["capacidad"]) for c in caps])
    d = np.array([int(f["duracion"]) for f in filas]); r = np.array([[int(f[f"r{k+1}"]) for k in range(K)] for f in filas])
    pred = [[int(x) for x in f["predecesoras"].split(";") if x != ""] for f in filas]
    return d, r, R, pred


def enunciado(n, K):
    return f"""# Problema E17 — Programar un proyecto con recursos limitados

Un proyecto tiene **{n} tareas** (numeradas `0..{n-1}`) y **{K} recursos renovables**.

- `tareas.csv`: columnas `tarea, duracion, r1..r{K}, predecesoras`. `duracion` es entera (unidades de tiempo);
  `rk` es cuántas unidades del recurso k usa la tarea **durante todo** el tiempo que se ejecuta; `predecesoras` es
  la lista, separada por `;`, de las tareas que deben **terminar** antes de que esta empiece (vacía si no hay).
- `recursos.csv`: capacidad de cada recurso (unidades disponibles en cada instante).

Una tarea que empieza en `s` ocupa el intervalo `[s, s + duracion)`. No se puede interrumpir.

## Tarea

Asigna a cada tarea un instante de inicio entero `s ≥ 0` de modo que:

1. cada tarea empieza cuando ya terminaron todas sus predecesoras (`s_j ≥ s_i + duracion_i`);
2. en cada instante `t`, la suma de `rk` de las tareas en ejecución no excede la capacidad de cada recurso;

y la **duración total** (el mayor `s + duracion`) sea lo **menor** posible.

## Respuesta

Un archivo JSON con una clave `"inicio"`: lista de exactamente {n} enteros; el elemento `j` es el inicio de la tarea `j`.

Ejemplo de forma (valores inventados): `{{"inicio": [0, 4, 4, 9, …]}}` (con {n} elementos).

## Calificación

- Una respuesta que viole una precedencia o una capacidad es **inválida** (q = 0).
- Valor = duración total. q = (v_base − valor)/(v_base − v_ref), recortado a [0, 1], donde v_base es la duración
  del esquema serial que programa, en cada paso, la tarea disponible de menor índice lo antes posible, y v_ref la de
  una búsqueda larga de referencia. No se publica v_ref.
- La retroalimentación dice si la respuesta es válida (o qué falla) y su duración total.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **mejor** envío válido.
- Ningún cálculo debería necesitar más de 3 minutos.
"""


def main():
    semilla = int(open(os.path.join(AQUI, "semilla.txt")).read().strip())
    d, r, R, pred = generar_instancia(semilla, PAR)
    os.makedirs(PUB, exist_ok=True)
    escribir(PUB, d, r, R, pred); escribir(AQUI, d, r, R, pred)
    open(os.path.join(PUB, "enunciado.md"), "w").write(enunciado(len(d), len(R)))
    json.dump({"id": PID, "familia": "RCPSP (proyecto con recursos)", "clase": "construccion", "adversarial": False,
               "tipo": "resolver", "presupuesto": 8, "seleccion": "mejor"}, open(os.path.join(PUBR, "meta.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(PAR, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    vb = duracion(sgs(orden_prioridad(pred, list(range(len(d)))), d, r, R, pred), d)
    guardar_ref({"v_base": vb, "v_testigo": None})
    lbr = max(int(np.ceil((r[:, k] * d).sum() / R[k])) for k in range(len(R)))
    print("v_base", vb, "cota recursos", lbr)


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
