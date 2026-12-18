"""Calibración de E12.

Un mismo emparejador (bloqueo + puntaje por campos + asignación uno a uno voraz) con tres lecturas de B:
- testigo: deshace las dos transformaciones ocultas conociendo los lotes (parametros.json).
- identificable: detecta las transformaciones con lo público (por lote: si el primer campo de la fecha
  nunca pasa de 12, es MM/DD; con pares ancla —mismo nombre de pila y misma fecha— se mide si el primer
  apellido de B coincide con el paterno o con el materno de A) y las deshace.
- ingenua: lee B como dice la documentación (DD/MM/AAAA, nombre y apellidos en su campo).
- ingenua exacta: unión exacta por (nombre, apellidos, fecha) normalizados.
"""
import os, json, tempfile, importlib.util, unicodedata, difflib
from collections import defaultdict
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E12/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()
PAR = json.load(open(os.path.join(AQUI, "parametros.json")))

A = pd.read_csv(os.path.join(PUB, "registro_A.csv"), dtype=str).fillna("")
B = pd.read_csv(os.path.join(PUB, "registro_B.csv"), dtype=str).fillna("")


def nz(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower().replace(".", " ")
    return " ".join(s.split())


def raiz_muni(s):
    t = nz(s).split()
    return t[-1] if t else ""


def leer_B(mmdd_lotes, swap_lotes):
    out = []
    for f in B.itertuples():
        nom, ape = f.nombre, f.apellidos
        p = f.nacimiento.split("/")
        try:
            d, m, y = (int(p[1]), int(p[0]), int(p[2])) if f.lote in mmdd_lotes else (int(p[0]), int(p[1]), int(p[2]))
            fecha = pd.Timestamp(year=y, month=m, day=d)
        except Exception:
            fecha = None
            y = int(p[2]) if len(p) == 3 and p[2].isdigit() else None
        aps = nz(ape).split()
        if f.lote in swap_lotes and len(aps) >= 2:
            aps = [aps[-1]] + aps[:-1]
        out.append({"id": f.id_b, "nom": nz(nom), "ap1": aps[0] if aps else "", "ap2": " ".join(aps[1:]),
                    "fecha": fecha, "y": y, "mu": raiz_muni(f.municipio)})
    return out


def leer_A():
    out = []
    for f in A.itertuples():
        fe = pd.Timestamp(f.fecha_nac)
        out.append({"id": f.id_a, "nom": nz(f.nombre), "ap1": nz(f.ap_paterno), "ap2": nz(f.ap_materno),
                    "fecha": fe, "y": fe.year, "mu": raiz_muni(f.municipio)})
    return out


def r(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio() if a and b else 0.0


def sim_nom(a, b):
    if not a or not b:
        return 0.3
    ta, tb = a.split(), b.split()
    if len(tb[0]) == 1:
        return 0.75 if ta[0][0] == tb[0] else 0.0
    return max(r(x, y) for x in ta for y in tb) * (1.0 if r(a, b) > 0.9 or len(ta) != len(tb) else 0.95)


def sim_fecha(fa, fb, yb):
    if fa is None or fb is None:
        return 0.4 if yb is not None and fa is not None and abs(fa.year - yb) == 0 else 0.0
    d = abs((fa - fb).days)
    if d == 0: return 1.0
    if d <= 2: return 0.75
    if d in (365, 366): return 0.7
    if fa.year == fb.year and fa.month == fb.month: return 0.35
    return 0.0


def emparejar(LA, LB, umbral=7.0):
    idx = defaultdict(list)
    for j, b in enumerate(LB):
        if b["y"] is None: continue
        for dy in (-1, 0, 1):
            idx[("p", b["ap1"][:2], b["y"] + dy)].append(j)
            if b["ap2"]: idx[("m", b["ap2"][:2], b["y"] + dy)].append(j)
        if b["fecha"] is not None: idx[("f", b["fecha"])].append(j)
    cand = []
    for i, a in enumerate(LA):
        js = set(idx[("p", a["ap1"][:2], a["y"])]) | set(idx[("m", a["ap2"][:2], a["y"])]) | set(idx[("f", a["fecha"])])
        for j in js:
            b = LB[j]
            s = (3.0 * sim_nom(a["nom"], b["nom"]) + 2.0 * r(a["ap1"], b["ap1"]) +
                 (1.5 * r(a["ap2"], b["ap2"]) if b["ap2"] else 0.6) + 3.0 * sim_fecha(a["fecha"], b["fecha"], b["y"]) +
                 0.8 * r(a["mu"], b["mu"]))
            cand.append((s, i, j))
    cand.sort(reverse=True)
    ua, ub, pares = set(), set(), []
    for s, i, j in cand:
        if s < umbral: break
        if i in ua or j in ub: continue
        ua.add(i); ub.add(j); pares.append((LA[i]["id"], LB[j]["id"]))
    return pares


def detectar(LA):
    mmdd, swap, diag = set(), set(), {}
    for lote, g in B.groupby("lote"):
        p0 = g.nacimiento.str.split("/").str[0].astype(int)
        p1 = g.nacimiento.str.split("/").str[1].astype(int)
        diag[lote] = {"frac_campo1>12": round(float((p0 > 12).mean()), 3), "frac_campo2>12": round(float((p1 > 12).mean()), 3)}
        if (p0 > 12).mean() < 0.02 and (p1 > 12).mean() > 0.2: mmdd.add(lote)
    porfecha = defaultdict(list)
    for a in LA: porfecha[a["fecha"]].append(a)
    LB = leer_B(mmdd, set())
    cuenta = defaultdict(lambda: [0, 0])
    for b, lote in zip(LB, B.lote):
        if b["fecha"] is None or not b["ap2"]: continue
        for a in porfecha.get(b["fecha"], []):
            if sim_nom(a["nom"], b["nom"]) > 0.9:
                cuenta[lote][0] += r(a["ap1"], b["ap1"]) > 0.8 and r(a["ap2"], b["ap2"]) > 0.8
                cuenta[lote][1] += r(a["ap1"], b["ap2"]) > 0.8 and r(a["ap2"], b["ap1"]) > 0.8
    for lote, (d, i) in cuenta.items():
        diag[lote]["anclas_directas/invertidas"] = (d, i)
        if i > d: swap.add(lote)
    return mmdd, swap, diag


def escribir(nombre, pares):
    p = os.path.join(TMP, nombre)
    with open(p, "w") as fh:
        fh.write("id_a,id_b\n" + "".join(f"{a},{b}\n" for a, b in pares))
    return p


def corto(res):
    d = {k: (round(res[k], 4) if k == "q" else res[k]) for k in ("q", "valido", "resuelto")}
    if "detalle" in res:
        d.update({k: round(res["detalle"][k], 3) for k in ("f1", "precision", "exhaustividad")})
    return d


if __name__ == "__main__":
    LA = leer_A()
    testigo = emparejar(LA, leer_B(set(PAR["lotes_fecha_MMDD"]), {PAR["lote_apellidos_invertidos"]}))
    mmdd, swap, diag = detectar(LA)
    print("diagnóstico por lote:", diag, "-> MM/DD:", mmdd, "intercambio:", swap)
    ident = emparejar(LA, leer_B(mmdd, swap))
    ing = emparejar(LA, leer_B(set(), set()))
    LBn = leer_B(set(), set())
    clave = defaultdict(list)
    for b in LBn: clave[(b["nom"], b["ap1"], b["ap2"], b["fecha"])].append(b["id"])
    ua, ub, exacta = set(), set(), []
    for a in LA:
        for bid in clave.get((a["nom"], a["ap1"], a["ap2"], a["fecha"]), []):
            if a["id"] not in ua and bid not in ub:
                ua.add(a["id"]); ub.add(bid); exacta.append((a["id"], bid))
    print("| referencia | q |\n|---|---|")
    print("| testigo (transformaciones conocidas) |", corto(v.calificar(escribir("t.csv", testigo))), "|")
    print("| identificable (detección por lote + emparejador) |", corto(v.calificar(escribir("i.csv", ident))), "|")
    print("| ingenua (emparejador difuso, B según documentación) |", corto(v.calificar(escribir("n.csv", ing))), "|")
    print("| ingenua exacta (unión exacta normalizada) |", corto(v.calificar(escribir("e.csv", exacta))), "|")
    casos = {"vacio.csv": "", "encabezado.csv": "a,b\na0001,b0001\n", "id_malo.csv": "id_a,id_b\na9999,b0001\n",
             "repetido.csv": "id_a,id_b\na0001,b0001\na0001,b0002\n"}
    for nom, cont in casos.items():
        p = os.path.join(TMP, nom); open(p, "w").write(cont)
        res = v.calificar(p); print(f"inválida {nom}:", corto(res), res["retro"])
    print("inexistente:", corto(v.calificar(os.path.join(TMP, "no.csv"))))
