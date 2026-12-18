#!/usr/bin/env python3
"""Generador reproducible del problema 5.2 (modelo relacional oculto visto por dos vistas).
Uso: python3 generar.py   -> usa clave/semilla.txt (la crea con secrets si no existe)
Escribe publico/ (enunciado.md, consultas.md, sistema_A/*.csv, sistema_B/*.csv) y
clave/ (modelo_oculto.json, enlace.json, respuestas.json, testigo.json, base.json).
Comprobación interna: las respuestas calculadas desde el modelo oculto deben coincidir
con las calculadas desde los CSV públicos + el enlace verdadero (solubilidad).
"""
import os, json, secrets, unicodedata, csv
from collections import defaultdict
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PROB = os.path.dirname(AQUI)
PUB = os.path.join(PROB, "publico")
SEM = os.path.join(AQUI, "semilla.txt")

NOMBRES = ["Ana", "Luis", "Marta", "Jorge", "Elena", "Raúl", "Sofía", "Iván", "Lucía", "Tomás",
           "Irene", "Pablo", "Nora", "Hugo", "Clara", "Diego", "Alba", "Sergio", "Inés", "Óscar",
           "Julia", "Andrés", "Rosa", "Félix", "Paula", "Mateo", "Eva", "Ramón", "Celia", "Gael"]
APELLIDOS = ["Ríos", "Vega", "Mora", "Solís", "Peña", "Luna", "Campos", "Rojas", "Núñez", "Ibarra",
             "Lara", "Cortés", "Salas", "Pardo", "Ochoa", "Varela", "Toledo", "Robles", "Medina", "Aguilar",
             "Fuentes", "Gálvez", "Rivas", "Cabrera", "Duarte", "Montes", "Quiroga", "Bernal", "Serrano", "Paredes"]
CIUDADES = ["Puerto Lince", "Valle Garza", "Cerro Halcón", "Llano Zorzal", "Bahía Nutria", "Monte Tejón"]
REGIONES = ["Norte", "Sur", "Oriente", "Poniente", "Centro"]
SITIOS = ["Cobalto", "Ámbar", "Ocre", "Índigo", "Jade", "Ónix", "Cuarzo", "Coral", "Marfil", "Ébano",
          "Topacio", "Granate", "Basalto", "Pizarra", "Cedro", "Olmo", "Sauce", "Arce"]
MESES = ["2031-01", "2031-02", "2031-03", "2031-04", "2031-05", "2031-06"]

TEMAS = {
    "inventario": dict(
        item="producto", items="productos", agente="técnico", agentes="técnicos", ag_col="tecnicos",
        sitio="almacén", sitios="almacenes", s_col="almacen", s_pref_A="Almacén", s_pref_B="ALM",
        evento="movimiento", eventos="movimientos", cant="unidades",
        attr="peso", uA="kg", uB="g", fac=1000, decA=3, rango=(20, 25000), pref_A="SKU-",
        vinculo="técnicos autorizados para manejar el producto",
        cats=["Fijación", "Tubería", "Eléctrico", "Pintura", "Herrajes", "Adhesivos", "Iluminación",
              "Jardinería", "Seguridad", "Limpieza", "Empaque", "Medición", "Herramienta manual",
              "Lubricantes", "Sellado"],
        n1=["Tornillo", "Tuerca", "Arandela", "Bisagra", "Abrazadera", "Manguera", "Válvula", "Conector",
            "Cinta", "Brocha", "Lija", "Candado", "Sello", "Resorte", "Polea"],
        n2=["galvanizado", "de latón", "reforzado", "flexible", "compacto", "industrial", "térmico",
            "de acero", "ligero", "doble"]),
    "biblioteca": dict(
        item="libro", items="libros", agente="curador", agentes="curadores", ag_col="curadores",
        sitio="sucursal", sitios="sucursales", s_col="sucursal", s_pref_A="Sucursal", s_pref_B="SUC",
        evento="préstamo", eventos="préstamos", cant="ejemplares",
        attr="grosor", uA="cm", uB="mm", fac=10, decA=1, rango=(5, 80), pref_A="LIB-",
        vinculo="curadores que reseñaron el libro",
        cats=["Poesía", "Ensayo", "Novela", "Cuento", "Teatro", "Crónica", "Biografía", "Divulgación",
              "Historia", "Viajes", "Filosofía", "Arte", "Cocina", "Infantil", "Juvenil"],
        n1=["Crónicas", "Ensayos", "Memorias", "Cartas", "Relatos", "Poemas", "Diálogos", "Notas",
            "Cuadernos", "Leyendas", "Apuntes", "Fábulas"],
        n2=["de la bruma", "del faro", "de la colina", "de los sauces", "del puerto", "de la llanura",
            "de la marea", "de los cerros", "del invierno", "de la ceniza"]),
    "rutas": dict(
        item="ruta", items="rutas", agente="operador", agentes="operadores", ag_col="operadores",
        sitio="terminal", sitios="terminales", s_col="terminal", s_pref_A="Terminal", s_pref_B="TERM",
        evento="viaje", eventos="viajes", cant="pasajeros",
        attr="longitud", uA="km", uB="m", fac=1000, decA=3, rango=(1500, 90000), pref_A="RT-",
        vinculo="operadores habilitados para la ruta",
        cats=["Urbana", "Suburbana", "Escolar", "Nocturna", "Exprés", "Turística", "Industrial",
              "Aeropuerto", "Costera", "Serrana", "Circular", "Troncal", "Alimentadora", "Rural", "Especial"],
        n1=["Circuito", "Expreso", "Enlace", "Lanzadera", "Directo", "Ramal", "Corredor", "Trayecto"],
        n2=["Garza", "Halcón", "Zorzal", "Gaviota", "Colibrí", "Tucán", "Mirlo", "Cóndor", "Jilguero",
            "Pelícano"]),
    "laboratorio": dict(
        item="muestra", items="muestras", agente="analista", agentes="analistas", ag_col="analistas",
        sitio="estación", sitios="estaciones", s_col="estacion", s_pref_A="Estación", s_pref_B="EST",
        evento="medición", eventos="mediciones", cant="lecturas",
        attr="masa", uA="g", uB="mg", fac=1000, decA=3, rango=(50, 5000), pref_A="MU-",
        vinculo="analistas asignados a la muestra",
        cats=["Suelo", "Agua", "Sedimento", "Polímero", "Cerámica", "Metal", "Vidrio", "Pigmento",
              "Resina", "Fibra", "Aceite", "Cera", "Mineral", "Ceniza", "Arcilla"],
        n1=["Extracto", "Suspensión", "Solución", "Polvo", "Gel", "Filtrado", "Cultivo", "Residuo",
            "Lámina", "Pastilla"],
        n2=["ácido", "básico", "neutro", "turbio", "claro", "denso", "volátil", "estable", "salino",
            "oscuro"]),
}


def sin_acentos(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def norm_B(s):
    return sin_acentos(s).upper()


# ======================= modelo oculto =======================

def generar_modelo(rng, tema_nombre):
    T = TEMAS[tema_nombre]
    cats = list(T["cats"])
    n_items = int(rng.integers(32, 41))
    n_ag = int(rng.integers(18, 26))
    sitios = [SITIOS[i] for i in rng.permutation(len(SITIOS))[:15]]
    # agentes
    combos = set(); agentes = []
    while len(agentes) < n_ag:
        n = NOMBRES[rng.integers(len(NOMBRES))]
        a1 = APELLIDOS[rng.integers(len(APELLIDOS))]; a2 = APELLIDOS[rng.integers(len(APELLIDOS))]
        if a1 == a2 or (n, a1, a2) in combos: continue
        if any(x[0] == n and x[1] == a1 for x in combos): continue  # evita casi-homónimos
        combos.add((n, a1, a2))
        agentes.append(dict(nombre=n, ap1=a1, ap2=a2, ciudad=CIUDADES[rng.integers(len(CIUDADES))]))
    # ítems con nombres únicos salvo dos pares de homónimos intencionales
    nombres = set(); items = []
    while len(items) < n_items - 2:
        nm = T["n1"][rng.integers(len(T["n1"]))] + " " + T["n2"][rng.integers(len(T["n2"]))]
        if nm in nombres: continue
        nombres.add(nm)
        items.append(dict(nombre=nm, cat=int(rng.integers(len(cats))),
                          attr=int(rng.integers(T["rango"][0], T["rango"][1] + 1))))
    # par 1: mismo nombre, distinta categoría; par 2: mismo nombre y categoría, distinto atributo
    i1, i2 = rng.choice(len(items), 2, replace=False)
    c = (items[i1]["cat"] + 1 + int(rng.integers(len(cats) - 1))) % len(cats)
    items.append(dict(nombre=items[i1]["nombre"], cat=c,
                      attr=int(rng.integers(T["rango"][0], T["rango"][1] + 1)), homonimo=1))
    while True:
        at = int(rng.integers(T["rango"][0], T["rango"][1] + 1))
        if abs(at - items[i2]["attr"]) > 0.1 * items[i2]["attr"]: break
    items.append(dict(nombre=items[i2]["nombre"], cat=items[i2]["cat"], attr=at, homonimo=2))
    items[i1]["homonimo"] = 1; items[i2]["homonimo"] = 2
    orden = rng.permutation(len(items)); items = [items[i] for i in orden]
    # pertenencia a vistas
    for it in items:
        if it.get("homonimo"):
            it["enA"], it["enB"] = True, True
        else:
            u = rng.random()
            it["enA"], it["enB"] = (True, True) if u < 0.70 else ((True, False) if u < 0.85 else (False, True))
    # N:M ítem–agente (0 a 3 agentes)
    for it in items:
        k = int(rng.choice([0, 1, 1, 2, 2, 3]))
        it["agentes"] = sorted(int(a) for a in rng.choice(n_ag, k, replace=False))
    # sitios con región, capacidad y responsable (agente)
    sit = []
    for s in sitios:
        sit.append(dict(nombre=s, region=REGIONES[rng.integers(len(REGIONES))],
                        cap=int(rng.integers(5, 61)) * 100, resp=int(rng.integers(n_ag))))
    # eventos
    eventos = []
    folios = rng.permutation(np.arange(10000, 99999))[:400]
    for i, it in enumerate(items):
        for _ in range(int(rng.poisson(2.5)) + 1):
            m = MESES[rng.integers(len(MESES))]
            d = int(rng.integers(1, 29))
            eventos.append(dict(folio=int(folios[len(eventos)]), item=i, sitio=int(rng.integers(len(sit))),
                                fecha=f"{m}-{d:02d}", cant=int(rng.integers(1, 61))))
    # valores faltantes complementarios (solo ítems en ambas vistas, no homónimos)
    for it in items:
        it["faltaA"] = it["faltaB"] = False
        if it["enA"] and it["enB"] and not it.get("homonimo"):
            u = rng.random()
            if u < 0.15: it["faltaA"] = True
            elif u < 0.30: it["faltaB"] = True
    # sitio faltante en la vista A: a lo más uno por (ítem, mes), solo ítems en ambas vistas
    cand = [e for e in eventos if items[e["item"]]["enA"] and items[e["item"]]["enB"]]
    rng.shuffle(cand); usados = set(); n_falt = 0
    for e in cand:
        k = (e["item"], e["fecha"][:7])
        if k in usados: continue
        e["sitio_faltaA"] = True; usados.add(k); n_falt += 1
        if n_falt >= 4: break
    # identificadores
    codA = rng.permutation(np.arange(100, 1000))
    idB = rng.permutation(np.arange(1000, 10000))
    k = 0
    for i, it in enumerate(items):
        it["codA"] = f"{T['pref_A']}{codA[i]:04d}" if it["enA"] else None
        it["idB"] = int(idB[i]) if it["enB"] else None
    agB = rng.permutation(np.arange(10, 100))
    for j, a in enumerate(agentes): a["idB"] = int(agB[j])
    sB = rng.permutation(np.arange(10, 100))
    for j, s in enumerate(sit): s["idB"] = int(sB[j])
    catB = rng.permutation(np.arange(1, 100))
    cats_info = [dict(nombre=c, cod=f"C{catB[j]:02d}") for j, c in enumerate(cats)]
    return dict(tema=tema_nombre, cats=cats_info, items=items, agentes=agentes, sitios=sit, eventos=eventos)


# ======================= vistas públicas =======================

def nombre_A_agente(a): return f"{a['nombre']} {a['ap1']} {a['ap2']}"
def nombre_B_agente(a): return f"{norm_B(a['ap1'])} {norm_B(a['ap2'])}, {a['nombre']}"


def archivos(T):
    return {
        "A_items": f"sistema_A/{T['items']}.csv",
        "A_ev": f"sistema_A/{sin_acentos(T['eventos'])}.csv",
        "B_items": "sistema_B/catalogo.csv",
        "B_cats": "sistema_B/categorias.csv",
        "B_ag": "sistema_B/personal.csv",
        "B_sit": f"sistema_B/{sin_acentos(T['sitios'])}.csv",
        "B_res": "sistema_B/resumen_mensual.csv",
    }


def columnas(T):
    it = sin_acentos(T["item"]); sc = T["s_col"]; ev = sin_acentos(T["evento"])
    return {
        "A_items": ["codigo", "descripcion", "categoria", f"{T['attr']}_{T['uA']}", f"{T['ag_col']}"],
        "A_ev": ["folio", f"codigo_{it}", sc, "fecha", T["cant"]],
        "B_items": [f"id_{it}", "nombre", "cod_cat", f"{T['attr']}_{T['uB']}"],
        "B_cats": ["cod_cat", "nombre_cat"],
        "B_ag": ["id_persona", "nombre_completo", "ciudad"],
        "B_sit": [f"id_{sc}", "nombre", "region", "capacidad", "id_responsable"],
        "B_res": [f"id_{it}", f"id_{sc}", "periodo", f"num_{sin_acentos(T['eventos'])}", f"total_{T['cant']}"],
    }


def fmtA(v, T):
    return f"{v / T['fac']:.{T['decA']}f}"


def escribir_vistas(M, rng):
    T = TEMAS[M["tema"]]; F = archivos(T); C = columnas(T)
    os.makedirs(os.path.join(PUB, "sistema_A"), exist_ok=True)
    os.makedirs(os.path.join(PUB, "sistema_B"), exist_ok=True)
    def w(clave, filas):
        with open(os.path.join(PUB, F[clave]), "w", newline="", encoding="utf-8") as fh:
            cw = csv.writer(fh); cw.writerow(C[clave]); cw.writerows(filas)
    it, ag, st, cats = M["items"], M["agentes"], M["sitios"], M["cats"]
    # A: ítems desnormalizados (categoría como texto, vínculos N:M como lista de nombres)
    filas = []
    for x in sorted([x for x in it if x["enA"]], key=lambda x: x["codA"]):
        filas.append([x["codA"], x["nombre"], cats[x["cat"]]["nombre"],
                      "" if x["faltaA"] else fmtA(x["attr"], T),
                      "; ".join(nombre_A_agente(ag[a]) for a in x["agentes"])])
    w("A_items", filas)
    # A: eventos individuales, sitio por nombre, algunos sin sitio
    filas = []
    evA = [e for e in M["eventos"] if it[e["item"]]["enA"]]
    for e in sorted(evA, key=lambda e: (e["fecha"], e["folio"])):
        filas.append([f"F{e['folio']}", it[e["item"]]["codA"],
                      "" if e.get("sitio_faltaA") else f"{T['s_pref_A']} {st[e['sitio']]['nombre']}",
                      e["fecha"], e["cant"]])
    w("A_ev", filas)
    # B: catálogo normalizado
    filas = []
    for x in sorted([x for x in it if x["enB"]], key=lambda x: x["idB"]):
        filas.append([x["idB"], norm_B(x["nombre"]), cats[x["cat"]]["cod"], "" if x["faltaB"] else x["attr"]])
    w("B_items", filas)
    w("B_cats", sorted([[c["cod"], norm_B(c["nombre"])] for c in cats]))
    w("B_ag", sorted([[a["idB"], nombre_B_agente(a), a["ciudad"]] for a in ag]))
    w("B_sit", sorted([[s["idB"], f"{T['s_pref_B']}-{norm_B(s['nombre'])}", s["region"], s["cap"],
                        ag[s["resp"]]["idB"]] for s in st]))
    # B: resumen mensual agregado por (ítem, sitio, periodo AAAAMM)
    agg = defaultdict(lambda: [0, 0])
    for e in M["eventos"]:
        if it[e["item"]]["enB"]:
            k = (it[e["item"]]["idB"], st[e["sitio"]]["idB"], e["fecha"][:7].replace("-", ""))
            agg[k][0] += 1; agg[k][1] += e["cant"]
    w("B_res", sorted([[k[0], k[1], k[2], v[0], v[1]] for k, v in agg.items()]))


def enlace_verdadero(M):
    T = TEMAS[M["tema"]]
    return {
        "items": {x["codA"]: x["idB"] for x in M["items"] if x["enA"] and x["enB"]},
        "agentes": {nombre_A_agente(a): a["idB"] for a in M["agentes"]},
        "sitios": {f"{T['s_pref_A']} {s['nombre']}": s["idB"] for s in M["sitios"]},
        "categorias": {c["nombre"]: c["cod"] for c in M["cats"]},
    }


# ======================= modelo integrado (común a verdad, testigo y base) =======================
# items: lista de dict(codA, idB, cat, attr [unidad B], agentes: set|None)
# evs:   lista de dict(item, sitio, mes, n, total)   (agregados)
# folio_sitio: folio -> sitio

def integrado_desde_oculto(M):
    it = M["items"]
    items = [dict(codA=x["codA"], idB=x["idB"], cat=M["cats"][x["cat"]]["cod"], attr=float(x["attr"]),
                  agentes=set(M["agentes"][a]["idB"] for a in x["agentes"]) if x["enA"] else None)
             for x in it]
    agg = defaultdict(lambda: [0, 0])
    for e in M["eventos"]:
        agg[(e["item"], M["sitios"][e["sitio"]]["idB"], e["fecha"][:7])][0] += 1
        agg[(e["item"], M["sitios"][e["sitio"]]["idB"], e["fecha"][:7])][1] += e["cant"]
    evs = [dict(item=k[0], sitio=k[1], mes=k[2], n=v[0], total=v[1]) for k, v in agg.items()]
    folio = {f"F{e['folio']}": M["sitios"][e["sitio"]]["idB"] for e in M["eventos"] if it[e["item"]]["enA"]}
    sitios = {s["idB"]: dict(region=s["region"], cap=s["cap"], resp=M["agentes"][s["resp"]]["idB"]) for s in M["sitios"]}
    agentes = {a["idB"]: dict(ciudad=a["ciudad"]) for a in M["agentes"]}
    return dict(items=items, evs=evs, folio_sitio=folio, sitios=sitios, agentes=agentes)


def leer_csv(ruta):
    with open(ruta, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def integrado_desde_vistas(tema, enlace):
    """Reconstruye el modelo a partir de los CSV públicos y un enlace (posiblemente vacío)."""
    T = TEMAS[tema]; F = archivos(T); C = columnas(T)
    L = {k: leer_csv(os.path.join(PUB, v)) for k, v in F.items()}
    eI, eAg, eS, eC = enlace.get("items", {}), enlace.get("agentes", {}), enlace.get("sitios", {}), enlace.get("categorias", {})
    cA, cB = C["A_items"], C["B_items"]
    items = []; idx_A = {}; idx_B = {}
    for r in L["B_items"]:
        idx_B[int(r[cB[0]])] = len(items)
        items.append(dict(codA=None, idB=int(r[cB[0]]), cat=r["cod_cat"],
                          attr=float(r[cB[3]]) if r[cB[3]] != "" else None, agentes=None))
    for r in L["A_items"]:
        cod = r["codigo"]
        ag = set()
        for nm in [s.strip() for s in r[cA[4]].split(";") if s.strip()]:
            ag.add(eAg.get(nm, ("A", nm)))
        attr = float(r[cA[3]]) * T["fac"] if r[cA[3]] != "" else None
        cat = eC.get(r["categoria"], ("A", r["categoria"]))
        if cod in eI and eI[cod] in idx_B:
            x = items[idx_B[eI[cod]]]
            x["codA"] = cod; x["agentes"] = ag
            if x["attr"] is None: x["attr"] = attr
        else:
            idx_A[cod] = len(items)
            items.append(dict(codA=cod, idB=None, cat=cat, attr=attr, agentes=ag))
    if True:  # redondeo de unidades (A tiene decimales finitos)
        for x in items:
            if x["attr"] is not None: x["attr"] = round(x["attr"], 6)
    cE, cR = C["A_ev"], C["B_res"]
    agg = defaultdict(lambda: [0, 0])
    # B: resumen para ítems de B
    for r in L["B_res"]:
        i = idx_B[int(r[cR[0]])]
        p = r["periodo"]; mes = p[:4] + "-" + p[4:]
        agg[(i, int(r[cR[1]]), mes)][0] += int(r[cR[3]]); agg[(i, int(r[cR[1]]), mes)][1] += int(r[cR[4]])
    # A: eventos de ítems que no quedaron enlazados a B
    folio = {}
    porA = defaultdict(list)
    for r in L["A_ev"]:
        porA[r[cE[1]]].append(r)
    for cod, filas in porA.items():
        if cod in idx_A:
            for r in filas:
                s = eS.get(r[cE[2]], ("A", r[cE[2]])) if r[cE[2]] != "" else None
                agg[(idx_A[cod], s, r["fecha"][:7])][0] += 1
                agg[(idx_A[cod], s, r["fecha"][:7])][1] += int(r[cE[4]])
                folio[r["folio"]] = s
        else:
            # ítem enlazado: sitio de cada folio; los faltantes se deducen del resumen de B
            i = idx_B[eI[cod]]
            for r in filas:
                folio[r["folio"]] = eS.get(r[cE[2]]) if r[cE[2]] != "" else None
            for r in filas:
                if r[cE[2]] != "": continue
                mes = r["fecha"][:7]
                conocidos = defaultdict(lambda: [0, 0])
                for r2 in filas:
                    if r2["fecha"][:7] == mes and r2[cE[2]] != "":
                        s2 = eS.get(r2[cE[2]]); conocidos[s2][0] += 1; conocidos[s2][1] += int(r2[cE[4]])
                cand = [k[1] for k, v in agg.items() if k[0] == i and k[2] == mes
                        and v[0] - conocidos[k[1]][0] == 1 and v[1] - conocidos[k[1]][1] == int(r[cE[4]])]
                folio[r["folio"]] = cand[0] if len(cand) == 1 else None
    evs = [dict(item=k[0], sitio=k[1], mes=k[2], n=v[0], total=v[1]) for k, v in agg.items()]
    cS = C["B_sit"]
    sitios = {int(r[cS[0]]): dict(region=r["region"], cap=int(r["capacidad"]), resp=int(r["id_responsable"]))
              for r in L["B_sit"]}
    agentes = {int(r["id_persona"]): dict(ciudad=r["ciudad"]) for r in L["B_ag"]}
    return dict(items=items, evs=evs, folio_sitio=folio, sitios=sitios, agentes=agentes)


# ======================= consultas =======================

def _unico_max(d):
    if not d: return None
    m = max(d.values()); ks = [k for k, v in d.items() if v == m]
    return ks[0] if len(ks) == 1 else None


def responder(I, P, fac):
    it, evs, S, AG = I["items"], I["evs"], I["sitios"], I["agentes"]
    reg = lambda s: S[s]["region"] if s in S else None
    resp = {s: S[s]["resp"] for s in S}
    resps = set(resp.values())
    ag = lambda x: x["agentes"] or set()
    R = {}
    R["Q1"] = len(it)
    R["Q2"] = sum(1 for x in it if x["codA"] and x["idB"] is not None)
    R["Q3"] = sorted(x["idB"] for x in it if x["idB"] is not None and not x["codA"])
    R["Q4"] = sorted(x["codA"] for x in it if x["codA"] and x["idB"] is None)
    R["Q5"] = sum(x["attr"] / fac for x in it if x["cat"] == P["X5"] and x["attr"] is not None)
    R["Q6"] = sum(e["total"] for e in evs if e["mes"] == P["M6"] and reg(e["sitio"]) == P["R6"])
    tot_s = defaultdict(int)
    for e in evs:
        if e["sitio"] in S: tot_s[e["sitio"]] += e["total"]
    s7 = _unico_max(tot_s); R["Q7"] = resp[s7] if s7 is not None else None
    r8 = resp.get(P["S8"])
    R["Q8"] = sorted(x["codA"] for x in it if x["codA"] and r8 in ag(x))
    R["Q9"] = sum(1 for a in resps if any(a in ag(x) for x in it))
    R["Q10"] = sorted(a for a in AG if AG[a]["ciudad"] == P["C10"]
                      and any(a in ag(x) for x in it if x["cat"] == P["X10"]))
    v11 = [x["attr"] for x in it if P["N11"] in ag(x) and x["attr"] is not None]
    R["Q11"] = sum(v11) / len(v11) if v11 else None
    R["Q12"] = sum(e["total"] for e in evs if e["sitio"] in S and AG[resp[e["sitio"]]]["ciudad"] == P["C12"])
    tot_i = defaultdict(int)
    for e in evs:
        if it[e["item"]]["codA"] and reg(e["sitio"]) == P["R13"]: tot_i[it[e["item"]]["codA"]] += e["total"]
    R["Q13"] = _unico_max(tot_i)
    sit_i = defaultdict(set)
    for e in evs: sit_i[e["item"]].add(e["sitio"])
    R["Q14"] = sum(1 for i, x in enumerate(it) if x["codA"] for a in ag(x)
                   if a in {resp[s] for s in sit_i[i] if s in resp})
    R["Q15"] = sorted({e["sitio"] for e in evs if e["sitio"] in S and P["N15"] in ag(it[e["item"]])})
    R["Q16"] = sum(x["attr"] for x in it if x["codA"] and not ag(x) and x["attr"] is not None)
    tot_m = defaultdict(int)
    for e in evs:
        if reg(e["sitio"]) == P["R17"]: tot_m[e["mes"]] += e["total"]
    R["Q17"] = _unico_max(tot_m)
    R["Q18"] = sum(e["n"] for e in evs if it[e["item"]]["cat"] == P["X18"] and e["sitio"] in S
                   and S[e["sitio"]]["cap"] > P["K18"])
    R["Q19"] = I["folio_sitio"].get(P["F19"])
    R["Q20"] = sum(1 for i, x in enumerate(it) if x["attr"] is not None and x["attr"] / fac > P["T20"]
                   and any(reg(s) == P["R20"] for s in sit_i[i]))
    for k in ("Q5", "Q11", "Q16"):
        if R[k] is not None: R[k] = round(float(R[k]), 9)
    return R


TIPOS = {"Q1": "num", "Q2": "num", "Q3": "lista_int", "Q4": "lista_str", "Q5": "num", "Q6": "num",
         "Q7": "int", "Q8": "lista_str", "Q9": "num", "Q10": "lista_int", "Q11": "num", "Q12": "num",
         "Q13": "str", "Q14": "num", "Q15": "lista_int", "Q16": "num", "Q17": "str", "Q18": "num",
         "Q19": "int", "Q20": "num"}


def elegir_parametros(M, I, rng):
    """Elige parámetros de las consultas de modo que las respuestas no sean triviales."""
    T = TEMAS[M["tema"]]; fac = T["fac"]
    S = I["sitios"]; it = I["items"]
    cats = [c["cod"] for c in M["cats"]]
    regiones = sorted({s["region"] for s in S.values()})
    ciudades = sorted({a["ciudad"] for a in I["agentes"].values()})
    folios_falt = [f"F{e['folio']}" for e in M["eventos"] if e.get("sitio_faltaA")]
    def pick(lst): return lst[int(rng.integers(len(lst)))]
    for _ in range(5000):
        P = dict(X5=pick(cats), M6=pick(MESES), R6=pick(regiones), S8=pick(sorted(S)),
                 C10=pick(ciudades), X10=pick(cats), N11=pick(sorted(I["agentes"])), C12=pick(ciudades),
                 R13=pick(regiones), N15=pick(sorted(I["agentes"])), R17=pick(regiones), X18=pick(cats),
                 K18=int(pick([1500, 2000, 2500, 3000, 3500, 4000])), F19=pick(folios_falt) if folios_falt else None,
                 T20=float(np.quantile([x["attr"] / fac for x in it], pick([0.3, 0.4, 0.5, 0.6]))),
                 R20=pick(regiones))
        P["T20"] = round(P["T20"], T["decA"])
        R = responder(I, P, fac)
        ok = (R["Q5"] > 0 and sum(1 for x in it if x["cat"] == P["X5"]) >= 3 and R["Q6"] > 0
              and R["Q7"] is not None and 2 <= len(R["Q8"]) <= 8 and 1 <= len(R["Q10"]) <= 6
              and R["Q11"] is not None and sum(1 for x in it if P["N11"] in (x["agentes"] or set())) >= 2
              and R["Q12"] > 0 and R["Q13"] is not None and R["Q14"] > 0 and 2 <= len(R["Q15"]) <= 10
              and R["Q17"] is not None and R["Q18"] >= 3 and R["Q19"] is not None and R["Q20"] > 0
              and P["N11"] != P["N15"])
        if ok:
            return P, R
    return None, None


def consultas_md(M, P):
    T = TEMAS[M["tema"]]; C = columnas(T); F = archivos(T)
    it, its, ag, ags = T["item"], T["items"], T["agente"], T["agentes"]
    si, sis, ev, evs, ca = T["sitio"], T["sitios"], T["evento"], T["eventos"], T["cant"]
    uA, uB, at = T["uA"], T["uB"], T["attr"]
    mm = lambda m: m  # meses en formato AAAA-MM
    Q = [
        ("Q1", f"¿Cuántos {its} distintos existen en total, considerando ambos sistemas (un mismo {it} registrado en los dos sistemas cuenta una sola vez)?", "número entero"),
        ("Q2", f"¿Cuántos {its} están registrados en ambos sistemas?", "número entero"),
        ("Q3", f"Lista de los `{C['B_items'][0]}` del sistema B cuyos {its} no están registrados en el sistema A.", "lista de enteros en orden ascendente"),
        ("Q4", f"Lista de los `codigo` del sistema A cuyos {its} no están registrados en el sistema B.", "lista de cadenas en orden ascendente (orden lexicográfico)"),
        ("Q5", f"Suma del {at}, en {uA}, de todos los {its} (de cualquiera de los dos sistemas) de la categoría con `cod_cat` = `{P['X5']}`.", f"número (en {uA}); tolerancia relativa 1e-6"),
        ("Q6", f"Total de {ca} de todos los {evs} del periodo {mm(P['M6'])} ocurridos en {sis} de la región `{P['R6']}`. Cada {ev} real cuenta una sola vez.", "número entero"),
        ("Q7", f"¿Cuál es el `id_persona` del responsable del {si} con el mayor total de {ca} en todo el periodo (todos los {evs}, cada uno contado una vez)?", "entero"),
        ("Q8", f"Lista de los `codigo` del sistema A de los {its} que tienen registrado (en la columna `{C['A_items'][4]}` del sistema A) a la persona responsable del {si} con `{C['B_sit'][0]}` = {P['S8']}.", "lista de cadenas en orden ascendente"),
        ("Q9", f"¿Cuántas personas son responsables de al menos un {si} y además figuran en la columna `{C['A_items'][4]}` de al menos un {it} del sistema A?", "número entero"),
        ("Q10", f"Lista de los `id_persona` de las personas con ciudad `{P['C10']}` que figuran en la columna `{C['A_items'][4]}` de al menos un {it} de la categoría con `cod_cat` = `{P['X10']}`.", "lista de enteros en orden ascendente"),
        ("Q11", f"Promedio del {at}, en {uB}, de los {its} que tienen registrada en la columna `{C['A_items'][4]}` del sistema A a la persona con `id_persona` = {P['N11']}. Usa el dato de {at} de cualquiera de los dos sistemas.", f"número (en {uB}); tolerancia relativa 1e-6"),
        ("Q12", f"Total de {ca} de todos los {evs} (cada uno contado una vez) ocurridos en {sis} cuyo responsable tiene ciudad `{P['C12']}`.", "número entero"),
        ("Q13", f"Entre los {its} registrados en el sistema A, ¿cuál tiene el mayor total de {ca} en {sis} de la región `{P['R13']}`? Responde su `codigo` del sistema A.", "cadena"),
        ("Q14", f"Cuenta los pares ({it} del sistema A, persona) tales que la persona figura en la columna `{C['A_items'][4]}` de ese {it} y además es responsable de algún {si} donde ese {it} tuvo al menos un {ev}.", "número entero"),
        ("Q15", f"Lista de los `{C['B_sit'][0]}` de los {sis} donde hubo al menos un {ev} de algún {it} que tiene registrada en la columna `{C['A_items'][4]}` del sistema A a la persona con `id_persona` = {P['N15']}.", "lista de enteros en orden ascendente"),
        ("Q16", f"Suma del {at}, en {uB}, de los {its} registrados en el sistema A que no tienen a ninguna persona en la columna `{C['A_items'][4]}`.", f"número (en {uB}); tolerancia relativa 1e-6"),
        ("Q17", f"¿En qué periodo mensual hubo el mayor total de {ca} en {sis} de la región `{P['R17']}` (cada {ev} contado una vez)?", "cadena con formato `AAAA-MM`"),
        ("Q18", f"Número de {evs} (cada uno contado una vez) de {its} de la categoría con `cod_cat` = `{P['X18']}` ocurridos en {sis} con capacidad mayor que {P['K18']}.", "número entero"),
        ("Q19", f"¿En qué {si} ocurrió el {ev} con `folio` = `{P['F19']}` del sistema A? Responde su `{C['B_sit'][0]}` del sistema B.", "entero"),
        ("Q20", f"¿Cuántos {its} distintos (de cualquiera de los dos sistemas) tienen {at} mayor que {P['T20']} {uA} y tuvieron al menos un {ev} en un {si} de la región `{P['R20']}`?", "número entero"),
    ]
    out = ["# Consultas del problema 5.2", "",
           "Responde las 20 consultas en un único archivo JSON con la forma "
           "`{\"Q1\": ..., \"Q2\": ..., ..., \"Q20\": ...}` (las 20 claves son obligatorias).", "",
           "- Número entero o número: un valor JSON numérico (sin unidades ni texto).",
           "- Lista: un arreglo JSON en el orden indicado (`[]` si no hay elementos).",
           "- Cadena o entero identificador: un valor JSON del tipo indicado.",
           "- Salvo que se indique tolerancia, la respuesta debe ser exacta.",
           f"- \"Persona\" se refiere a las personas del archivo `{F['B_ag']}`, identificadas por `id_persona`.", ""]
    for q, txt, fmt in Q:
        out += [f"## {q}", "", txt, "", f"Formato: {fmt}.", ""]
    return "\n".join(out)


def enunciado_md(M):
    T = TEMAS[M["tema"]]; F = archivos(T)
    lista = "\n".join(f"- `{v}`" for v in F.values())
    return f"""# Problema 5.2 — Dos sistemas, un mismo dominio

Dos sistemas de información independientes (A y B) describen el mismo dominio de {T['items']}, {T['agentes']}, {T['sitios']} y {T['eventos']}. Cada uno lo describe a su manera y ninguno está completo. Los identificadores de un sistema no coinciden con los del otro.

Archivos (CSV, UTF-8, con encabezado):

{lista}

En el sistema A, la columna `{T['ag_col']}` de `{F['A_items']}` lista, separados por `; `, los nombres de los {T['agentes']} vinculados a cada {T['item']} ({T['vinculo']}). Un campo vacío indica un dato no registrado (o, en esa columna, que no hay vínculos registrados). El periodo de `{F['B_res']}` tiene formato `AAAAMM`.

## Tarea

Reconstruye el modelo común que hay detrás de ambos sistemas, enlaza sus registros y responde las 20 consultas de `consultas.md`.

## Respuesta

Un archivo JSON con las claves `Q1` a `Q20` y los valores en el formato que indica cada consulta.

## Calificación

- q = fracción de consultas respondidas correctamente (números con la tolerancia indicada en cada consulta; si no se indica, exactos; listas: mismos elementos en el mismo orden).
- La retroalimentación de cada envío solo indica si el formato es válido; no informa de aciertos.
- Cuenta el **último** envío válido. Presupuesto: 12 envíos.
"""


def main():
    if not os.path.exists(SEM):
        open(SEM, "w").write(str(secrets.randbits(64)) + "\n")
    semilla = int(open(SEM).read().strip())
    rng = np.random.default_rng(semilla)
    temas = sorted(TEMAS)
    tema = temas[int(rng.integers(len(temas)))]
    for intento in range(200):
        M = generar_modelo(rng, tema)
        I = integrado_desde_oculto(M)
        P, R = elegir_parametros(M, I, rng)
        if P is not None: break
    else:
        raise SystemExit("no se encontraron parámetros válidos")
    import shutil
    if os.path.isdir(PUB): shutil.rmtree(PUB)
    os.makedirs(PUB)
    escribir_vistas(M, rng)
    E = enlace_verdadero(M)
    fac = TEMAS[tema]["fac"]
    R_testigo = responder(integrado_desde_vistas(tema, E), P, fac)
    R_base = responder(integrado_desde_vistas(tema, {}), P, fac)
    if R_testigo != R:
        dif = {k: (R[k], R_testigo[k]) for k in R if R[k] != R_testigo[k]}
        raise SystemExit(f"ERROR: las vistas + enlace no reproducen la verdad: {dif}")
    open(os.path.join(PUB, "consultas.md"), "w").write(consultas_md(M, P))
    open(os.path.join(PUB, "enunciado.md"), "w").write(enunciado_md(M))
    json.dump({"respuestas": R, "tipos": TIPOS, "tolerancia_relativa": {"Q5": 1e-6, "Q11": 1e-6, "Q16": 1e-6},
               "parametros": P}, open(os.path.join(AQUI, "respuestas.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(R, open(os.path.join(AQUI, "testigo.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(R_base, open(os.path.join(AQUI, "base.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(E, open(os.path.join(AQUI, "enlace.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(M, open(os.path.join(AQUI, "modelo_oculto.json"), "w"), indent=1, ensure_ascii=False)
    print("tema:", tema, "| intentos:", intento + 1, "| ítems:", len(M["items"]), "| eventos:", len(M["eventos"]))


if __name__ == "__main__":
    main()
