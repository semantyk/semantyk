"""Calibración de E13.

- testigo: suma exacta de átomos (testigo.json).
- identificable (solo público): (1) repara las tablas: un origen con todas sus fracciones conocidas que
  suman < 1 perdió una fila; el receptor es el destino cuyo salto en el año del cambio cuadra con lo que
  falta; (2) construye las "piezas" mínimas (refinamiento común de las cuatro geografías) siguiendo las
  tablas hacia adelante; (3) ajusta a cada pieza una tendencia log-cuadrática con todas las series
  observadas (cada valor publicado = suma de sus piezas) y las fracciones conocidas como restricciones;
  (4) predice repartiendo el valor observado de cada unidad vigente según las proporciones del modelo.
- ingenua: tabla de correspondencia estándar: fracciones encadenadas (blancos repartidos según el valor de
  los destinos en el año del cambio, filas faltantes ignoradas) aplicadas como proporciones constantes a todos los años.
"""
import os, json, tempfile, importlib.util
from collections import defaultdict
import numpy as np
import pandas as pd
from scipy.optimize import least_squares

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E13/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()
CAMBIOS = [2006, 2012, 2018]
INI = [2000, 2006, 2012, 2018]; FIN = [2005, 2011, 2017, 2025]

ser = pd.read_csv(os.path.join(PUB, "series.csv"))
obs = {(r.unidad, int(r.anio)): float(r.valor) for r in ser.itertuples()}
obj = pd.read_csv(os.path.join(PUB, "objetivos.csv"))
geo = [sorted(ser[(ser.anio == INI[k])].unidad.unique()) for k in range(4)]
tab = []
for tc in CAMBIOS:
    t = pd.read_csv(os.path.join(PUB, f"equivalencias_{tc}.csv"))
    tab.append([(r.origen, r.destino, None if pd.isna(r.fraccion) else float(r.fraccion)) for r in t.itertuples()])


def epoca(t):
    return sum(1 for tc in CAMBIOS if t >= tc)


def escribir(nombre, pred, sd, nota="calibración"):
    p = os.path.join(TMP, nombre)
    json.dump({"y": pred, "sd": sd, "nota": nota}, open(p, "w"))
    return p


# ---------- ingenua ----------
def fracciones_rellenas(filas, tc):
    """Blancos: lo que falta del origen se reparte entre sus destinos en blanco en proporción al valor de
    esos destinos en el primer año del cambio."""
    por_o = defaultdict(list)
    for o, d, f in filas: por_o[o].append((d, f))
    out = {}
    for o, lst in por_o.items():
        known = sum(f for _, f in lst if f is not None)
        bl = [d for d, f in lst if f is None]
        tot = sum(obs[(d, tc)] for d in bl)
        for d, f in lst:
            out[(o, d)] = f if f is not None else max(0.0, 1 - known) * obs[(d, tc)] / tot
    return out


def ingenua():
    F = [fracciones_rellenas(t, tc) for t, tc in zip(tab, CAMBIOS)]
    pred = {}
    for u in obj.unidad.unique():
        share = {3: {u: 1.0}}
        for k in (2, 1, 0):
            sh = defaultdict(float)
            for (o, d), f in F[k].items():
                if d in share[k + 1]: sh[o] += f * share[k + 1][d]
            share[k] = sh
        for t in obj[obj.unidad == u].anio:
            k = epoca(t)
            pred[f"{u}|{t}"] = sum(s * obs[(o, t)] for o, s in share[k].items())
    return pred


# ---------- identificable ----------
def reparar():
    tab2 = [list(t) for t in tab]
    reparadas = []
    for k, tc in enumerate(CAMBIOS):
        filas = tab2[k]
        por_o = defaultdict(list); por_d = defaultdict(list)
        for o, d, f in filas: por_o[o].append((d, f)); por_d[d].append((o, f))
        # crecimiento típico de destinos completos
        ratios = []
        for d, lst in por_d.items():
            if all(f is not None for _, f in lst):
                ratios.append(obs[(d, tc)] / sum(f * obs[(o, tc - 1)] for o, f in lst))
        g = float(np.median(ratios))
        for o, lst in por_o.items():
            if any(f is None for _, f in lst):
                continue
            falta = 1 - sum(f for _, f in lst)
            if falta < 0.02:
                continue
            masa = falta * obs[(o, tc - 1)] * g
            mejor, err = None, np.inf
            for d, lst_d in por_d.items():
                if d == o:
                    continue
                conocidos = sum((f if f is not None else np.nan) * obs[(oo, tc - 1)] for oo, f in lst_d)
                if np.isnan(conocidos):
                    # destino con fracciones en blanco: usa la continuidad de sus orígenes completos
                    continue
                exceso = obs[(d, tc)] - conocidos * g
                e = abs(exceso - masa) / masa
                if e < err: mejor, err = d, e
            if mejor is not None:
                filas.append((o, mejor, falta)); reparadas.append((tc, o, mejor, round(falta, 4), round(err, 3)))
    return tab2, reparadas


def piezas(tab2):
    unid = {(0, u): [f"P:{u}"] for u in geo[0]}
    hijos = defaultdict(list)
    for k in range(3):
        por_o = defaultdict(list)
        for o, d, f in tab2[k]: por_o[o].append(d)
        nuevas = defaultdict(list)
        for o, ds in por_o.items():
            ps = unid[(k, o)]
            if len(ds) == 1:
                nuevas[ds[0]] += ps
            else:
                if len(ps) != 1:
                    raise RuntimeError(f"origen mixto que se divide: {o}")
                for d in ds:
                    h = f"{ps[0]}>{d}"; hijos[ps[0]].append(h); nuevas[d].append(h)
        for d in geo[k + 1]:
            unid[(k + 1, d)] = nuevas[d]

    def hojas(p):
        return [p] if p not in hijos else [x for h in hijos[p] for x in hojas(h)]

    H = {key: sorted({x for p in ps for x in hojas(p)}) for key, ps in unid.items()}
    return H, unid, hijos, hojas


def identificable():
    tab2, reparadas = reparar()
    H, unid, hijos, hojas = piezas(tab2)
    leaves = sorted({x for hs in H.values() for x in hs}); idx = {l: i for i, l in enumerate(leaves)}
    nL = len(leaves)
    filas_obs = []
    for (k, u), hs in H.items():
        ii = [idx[l] for l in hs]
        for t in range(INI[k], FIN[k] + 1):
            filas_obs.append((ii, t, np.log(obs[(u, t)])))
    filas_fr = []
    for k, tc in enumerate(CAMBIOS):
        por_o = defaultdict(list)
        for o, d, f in tab2[k]: por_o[o].append((d, f))
        for o, lst in por_o.items():
            if len(lst) < 2: continue
            p = unid[(k, o)][0]
            for d, f in lst:
                if f is None or f <= 0: continue
                ii = [idx[l] for l in hojas(f"{p}>{d}")]
                filas_fr.append((ii, tc - 1, np.log(f * obs[(o, tc - 1)])))
    # inicialización
    a0 = np.zeros(nL); cnt = np.zeros(nL)
    for ii, t, ly in filas_obs:
        for i in ii: a0[i] += ly - np.log(len(ii)); cnt[i] += 1
    a0 /= np.maximum(cnt, 1)

    def modelo(th, ii, t):
        a, b, c = th[:nL], th[nL:2 * nL], th[2 * nL:]
        tau = (t - 2012) / 10
        return np.logaddexp.reduce(a[ii] + b[ii] * tau + c[ii] * tau ** 2)

    def res(th):
        r = [modelo(th, ii, t) - ly for ii, t, ly in filas_obs]
        r += [2.0 * (modelo(th, ii, t) - ly) for ii, t, ly in filas_fr]
        r += list(3.0 * th[2 * nL:])
        return np.array(r)

    sol = least_squares(res, np.r_[a0, np.zeros(2 * nL)], method="trf", x_scale="jac")
    th = sol.x
    resid = res(th)[:len(filas_obs)]
    s_rel = float(np.sqrt(np.mean(resid ** 2)))
    pred, sd = {}, {}
    for u, t in zip(obj.unidad, obj.anio):
        k = epoca(t)
        hu = set(H[(3, u)])
        tot = 0.0; var = 0.0
        for w in geo[k]:
            hw = H[(k, w)]
            inter = [idx[l] for l in hw if l in hu]
            if not inter: continue
            frac = np.exp(modelo(th, inter, t) - modelo(th, [idx[l] for l in hw], t))
            tot += frac * obs[(w, t)]
            var += (min(frac, 1 - frac) * obs[(w, t)] * 0.05) ** 2
        pred[f"{u}|{t}"] = float(tot)
        sd[f"{u}|{t}"] = float(np.sqrt(var + (s_rel * tot) ** 2) + 1e-6 * tot + 1e-9)
    return pred, sd, reparadas, s_rel


def corto(r):
    d = {k: (round(r[k], 4) if k == "q" else r[k]) for k in ("q", "valido", "resuelto")}
    if "detalle" in r:
        d["err_medio"] = round(r["detalle"]["err_rel_medio"], 4); d["crps"] = round(r["detalle"]["crps"], 4)
    return d


if __name__ == "__main__":
    pi = ingenua()
    sd_i = {k: 0.05 * abs(x) + 1e-9 for k, x in pi.items()}
    pid, sdd, reparadas, s_rel = identificable()
    print("filas reparadas (tabla, origen, destino, fracción, error de ajuste):", reparadas, " residuo log:", round(s_rel, 4))
    print("| referencia | q |\n|---|---|")
    print("| testigo (suma exacta de átomos) |", corto(v.calificar(os.path.join(AQUI, "testigo.json"))), "|")
    print("| identificable (piezas + tendencias + reparación) |", corto(v.calificar(escribir("id.json", pid, sdd))), "|")
    print("| ingenua (fracciones encadenadas constantes) |", corto(v.calificar(escribir("in.json", pi, sd_i))), "|")
    k0 = list(pi)[0]
    casos = {"vacio.json": "", "no_json.json": "unidad,anio\n",
             "sin_sd.json": json.dumps({"y": pi, "nota": "x"}),
             "faltan.json": json.dumps({"y": {k0: 1.0}, "sd": {k0: 1.0}, "nota": "x"}),
             "sd_neg.json": json.dumps({"y": pi, "sd": {k: -1 for k in pi}, "nota": "x"})}
    for nom, cont in casos.items():
        p = os.path.join(TMP, nom); open(p, "w").write(cont)
        r = v.calificar(p); print(f"inválida {nom}:", corto(r), r["retro"])
    print("inexistente:", corto(v.calificar(os.path.join(TMP, "no.json"))))
