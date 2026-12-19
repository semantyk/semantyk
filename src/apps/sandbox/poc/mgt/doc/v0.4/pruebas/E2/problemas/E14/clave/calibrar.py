"""Calibración de E14.

- testigo: efectos verdaderos por subgrupo ponderados por la mezcla de cada población.
- identificable: modelo aditivo (edad + severidad, para el riesgo base y para el efecto) en escala de
  probabilidad; cada proporción publicada (estudio 1 por edad × tratamiento, estudio 2 por severidad ×
  tratamiento) es la media de los subgrupos ponderada por el diseño publicado -> sistema lineal de 10
  ecuaciones y 8 incógnitas, resuelto por mínimos cuadrados ponderados (binomiales). sd por la covarianza.
- ingenua: promedio de los dos efectos crudos, igual para todas las poblaciones.
- ingenua 2: efectos crudos por edad (estudio 1) y por severidad (estudio 2), combinados aditivamente,
  sin corregir la confusión que queda dentro de cada desglose.
"""
import os, json, tempfile, importlib.util
import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E14/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()
EDAD = ["joven", "media", "mayor"]; SEV = ["leve", "grave"]

d1 = pd.read_csv(os.path.join(PUB, "estudio1_diseno.csv")); d2 = pd.read_csv(os.path.join(PUB, "estudio2_diseno.csv"))
r1 = pd.read_csv(os.path.join(PUB, "estudio1_resultados_por_edad.csv"))
r2 = pd.read_csv(os.path.join(PUB, "estudio2_resultados_por_severidad.csv"))
a1 = pd.read_csv(os.path.join(PUB, "estudio1_agregado.csv")); a2 = pd.read_csv(os.path.join(PUB, "estudio2_agregado.csv"))
po = pd.read_csv(os.path.join(PUB, "poblaciones_objetivo.csv"))
pobs = sorted(po.poblacion.unique())


def x(e, s, t):
    return np.array([1, e == 1, e == 2, s, t, t * (e == 1), t * (e == 2), t * s], dtype=float)


def n_d(d, e, s, t):
    return float(d[(d.edad == EDAD[e]) & (d.severidad == SEV[s]) & (d.tratamiento == t)].n.iloc[0])


filas, yv, wv = [], [], []
for f in r1.itertuples():
    e = EDAD.index(f.edad); t = int(f.tratamiento)
    ns = np.array([n_d(d1, e, s, t) for s in range(2)])
    filas.append(sum(ns[s] / ns.sum() * x(e, s, t) for s in range(2)))
    p = f.recuperados / f.n; yv.append(p); wv.append(f.n / max(p * (1 - p), 1e-3))
for f in r2.itertuples():
    s = SEV.index(f.severidad); t = int(f.tratamiento)
    ns = np.array([n_d(d2, e, s, t) for e in range(3)])
    filas.append(sum(ns[e] / ns.sum() * x(e, s, t) for e in range(3)))
    p = f.recuperados / f.n; yv.append(p); wv.append(f.n / max(p * (1 - p), 1e-3))
Xm, yv, W = np.array(filas), np.array(yv), np.diag(wv)
cov = np.linalg.inv(Xm.T @ W @ Xm)
th = cov @ Xm.T @ W @ yv
res = yv - Xm @ th
chi2 = float(res @ W @ res)


def ate_vec(pob):
    g = po[po.poblacion == pob]
    return sum(r.proporcion * (x(EDAD.index(r.edad), SEV.index(r.severidad), 1) - x(EDAD.index(r.edad), SEV.index(r.severidad), 0))
               for r in g.itertuples())


ident = {p: float(ate_vec(p) @ th) for p in pobs}
infl = max(1.0, chi2 / 2)  # 2 grados de libertad sobrantes
sd_id = {p: float(np.sqrt(ate_vec(p) @ cov @ ate_vec(p) * infl)) for p in pobs}

crudo = [b.recuperados.iloc[1] / b.n.iloc[1] - b.recuperados.iloc[0] / b.n.iloc[0] for b in (a1, a2)]
ing = {p: float(np.mean(crudo)) for p in pobs}
rd_e = {f: (lambda g: g.recuperados.iloc[1] / g.n.iloc[1] - g.recuperados.iloc[0] / g.n.iloc[0])(r1[r1.edad == f].sort_values("tratamiento")) for f in EDAD}
rd_s = {f: (lambda g: g.recuperados.iloc[1] / g.n.iloc[1] - g.recuperados.iloc[0] / g.n.iloc[0])(r2[r2.severidad == f].sort_values("tratamiento")) for f in SEV}
media = np.mean(list(rd_e.values()))
ing2 = {p: float(sum(r.proporcion * (rd_e[r.edad] + rd_s[r.severidad] - np.mean(list(rd_s.values())))
                     for r in po[po.poblacion == p].itertuples())) for p in pobs}


def escribir(nombre, y, sd):
    p = os.path.join(TMP, nombre); json.dump({"y": y, "sd": sd, "nota": "calibración"}, open(p, "w")); return p


def corto(r):
    d = {k: (round(r[k], 4) if k == "q" else r[k]) for k in ("q", "valido", "resuelto")}
    if "detalle" in r:
        d["err_abs"] = round(r["detalle"]["err_abs_medio"], 4); d["crps"] = round(r["detalle"]["crps"], 4)
    return d


print(f"efectos crudos: {np.round(crudo, 4)}; chi2 del modelo aditivo (2 gl): {chi2:.2f}")
print("| referencia | q |\n|---|---|")
print("| testigo (efectos verdaderos por subgrupo) |", corto(v.calificar(os.path.join(AQUI, "testigo.json"))), "|")
print("| identificable (modelo aditivo, ecuaciones de mezcla) |", corto(v.calificar(escribir("id.json", ident, sd_id))), "|")
print("| ingenua (promedio de efectos crudos) |", corto(v.calificar(escribir("in.json", ing, {p: 0.03 for p in pobs}))), "|")
print("| ingenua 2 (desgloses crudos combinados) |", corto(v.calificar(escribir("in2.json", ing2, {p: 0.03 for p in pobs}))), "|")
casos = {"vacio.json": "", "no_json.json": "P01,0.1", "sin_nota.json": json.dumps({"y": ing, "sd": {p: 0.1 for p in pobs}}),
         "faltan.json": json.dumps({"y": {"P01": 0.1}, "sd": {"P01": 0.1}, "nota": "x"}),
         "sd_cero.json": json.dumps({"y": ing, "sd": {p: 0 for p in pobs}, "nota": "x"})}
for nom, cont in casos.items():
    p = os.path.join(TMP, nom); open(p, "w").write(cont)
    r = v.calificar(p); print(f"inválida {nom}:", corto(r), r["retro"])
print("inexistente:", corto(v.calificar(os.path.join(TMP, "no.json"))))
