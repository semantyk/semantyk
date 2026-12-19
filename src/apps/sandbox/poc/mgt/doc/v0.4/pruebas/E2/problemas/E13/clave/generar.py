"""Generador del problema E13 (series territoriales en geografías cambiantes).

Modelo oculto:
- "Átomos" territoriales no observados; cada uno con una serie anual 2000–2025:
  x_a(t) = v_a · exp(r_a·τ + c_a·τ²) · e_a(t), τ = (t − 2000)/10, e_a ruido AR(1) multiplicativo.
- Cuatro geografías (vigentes 2000–2005, 2006–2011, 2012–2017, 2018–2025); cada una es una partición de
  los átomos en unidades. Entre geografías hay divisiones (la unidad se retira y nacen dos), fusiones (nace
  una nueva) y transferencias (un átomo pasa de una unidad a otra; ambas conservan su código).
  Restricción de identificabilidad: una unidad con varios orígenes (fusión o receptora) no se divide ni
  cede territorio después.
- Serie publicada: valor de cada unidad vigente cada año (suma de sus átomos) con ruido de medición 0,4 %.
- Tablas de equivalencia por cambio: origen, destino, fracción del valor del origen en el último año
  antes del cambio. Incompletas: ~35 % de las fracciones no triviales en blanco y, en una tabla, una fila
  de transferencia eliminada por completo.
- Objetivo: unidades actuales cuya composición no se observa en ciertos años 2000–2017; verdad = suma
  exacta de átomos (sin ruido de medición).
Todo se genera desde semilla.txt.
"""
import os, json, secrets
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E13"
PUB = os.path.join(RAIZ_PUB, "publico")
ANIOS = np.arange(2000, 2026)
CAMBIOS = [2006, 2012, 2018]
SIL = ["al", "be", "co", "du", "en", "fa", "gi", "ho", "ir", "ju", "ka", "lo", "mu", "ne", "or", "pi", "qua", "ru",
       "se", "ti", "ul", "va", "xe", "yo", "za", "tlan", "pec", "mal", "cuen", "dor"]


def main():
    ruta_sem = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(ruta_sem):
        open(ruta_sem, "w").write(str(secrets.randbits(63)))
    semilla = int(open(ruta_sem).read().strip())
    rng = np.random.default_rng(semilla)
    while True:
        res = intento(rng)
        if res is not None:
            break
    G, tablas, eliminada, X, nA = res
    escribir(rng, semilla, G, tablas, eliminada, X, nA)


def intento(rng):
    nA = int(rng.integers(64, 76))
    tau = (ANIOS - 2000) / 10.0
    v = rng.lognormal(8.6, 0.7, size=nA)
    r = rng.normal(0.18, 0.30, size=nA)
    c = rng.normal(0.0, 0.025, size=nA)
    e = np.zeros((nA, len(ANIOS)))
    for k in range(1, len(ANIOS)):
        e[:, k] = 0.6 * e[:, k - 1] + rng.normal(0, 0.012, size=nA)
    X = v[:, None] * np.exp(r[:, None] * tau[None, :] + c[:, None] * tau[None, :] ** 2 + e)
    # G0
    perm = list(rng.permutation(nA))
    G0, mixto, sig = {}, {}, [0]

    def nuevo():
        sig[0] += 1
        return f"T{sig[0]:03d}"

    while perm:
        k = int(rng.choice([1, 2, 2, 3, 3, 4]))
        u = nuevo(); G0[u] = set(int(a) for a in perm[:k]); perm = perm[k:]; mixto[u] = False
    G = [G0]
    tablas = []
    for tc in CAMBIOS:
        prev = G[-1]
        cur = {u: set(s) for u, s in prev.items()}
        origen = {u: {u} for u in cur}  # origen(es) en prev de cada unidad de cur
        usados = set()
        libres = lambda cond: [u for u in cur if u not in usados and cond(u)]
        # divisiones
        for _ in range(int(rng.integers(2, 4))):
            cand = libres(lambda u: not mixto[u] and len(cur[u]) >= 2)
            if not cand: break
            u = cand[int(rng.integers(len(cand)))]
            ats = list(cur.pop(u)); rng.shuffle(ats)
            k = int(rng.integers(1, len(ats)))
            for parte in (ats[:k], ats[k:]):
                w = nuevo(); cur[w] = set(parte); origen[w] = {u}; mixto[w] = False; usados.add(w)
            origen.pop(u); usados.add(u)
        # fusiones
        for _ in range(int(rng.integers(1, 3))):
            cand = libres(lambda u: True)
            if len(cand) < 2: break
            a, b = [cand[i] for i in rng.choice(len(cand), size=2, replace=False)]
            w = nuevo(); cur[w] = cur.pop(a) | cur.pop(b); origen[w] = origen.pop(a) | origen.pop(b)
            mixto[w] = True; usados |= {a, b, w}
        # transferencias
        for _ in range(int(rng.integers(1, 3))):
            cand = libres(lambda u: not mixto[u] and len(cur[u]) >= 2 and u in prev)
            if not cand: break
            d = cand[int(rng.integers(len(cand)))]
            rec = libres(lambda u: u != d)
            if not rec: break
            rcv = rec[int(rng.integers(len(rec)))]
            # cede el átomo más pequeño en el año previo al cambio (transferencias "de borde")
            it = int(np.searchsorted(ANIOS, tc - 1))
            at = min(cur[d], key=lambda a: X[a, it])
            cur[d].remove(at); cur[rcv].add(at)
            origen[rcv] = origen[rcv] | {d}; mixto[rcv] = True; usados |= {d, rcv}
        # tabla
        it = int(np.searchsorted(ANIOS, tc - 1))
        filas = []
        for o, so in prev.items():
            tot = X[list(so), it].sum()
            for dd, sd in cur.items():
                inter = so & sd
                if inter:
                    filas.append({"origen": o, "destino": dd, "fraccion": float(X[list(inter), it].sum() / tot),
                                  "tipo": "trivial" if inter == so and sd == so else "parcial" if inter != so else "completo"})
        tablas.append(filas)
        G.append(cur)
    # elegir fila eliminada: transferencia (origen != destino, origen sigue existiendo con su código)
    cand = []
    for k, filas in enumerate(tablas):
        for f in filas:
            if f["origen"] != f["destino"] and f["origen"] in G[k + 1] and f["fraccion"] < 0.5:
                cand.append((k, f))
    if not cand:
        return None
    k, f = cand[int(rng.integers(len(cand)))]
    eliminada = {"tabla": CAMBIOS[k], **f}
    return G, tablas, eliminada, X, nA


def geo_de(anio):
    return sum(1 for tc in CAMBIOS if anio >= tc)


def escribir(rng, semilla, G, tablas, eliminada, X, nA):
    os.makedirs(PUB, exist_ok=True)
    nombres, usados = {}, set()
    todos = sorted({u for g in G for u in g})
    for u in todos:
        while True:
            n = "".join(rng.choice(SIL, size=rng.integers(2, 4))).capitalize()
            if n not in usados:
                usados.add(n); nombres[u] = n; break
    # vigencia
    vig = {}
    for k, g in enumerate(G):
        ini = 2000 if k == 0 else CAMBIOS[k - 1]
        fin = CAMBIOS[k] - 1 if k < 3 else 2025
        for u in g:
            a, b = vig.get(u, (ini, fin))
            vig[u] = (min(a, ini), max(b, fin))
    with open(os.path.join(PUB, "unidades.csv"), "w") as fh:
        fh.write("codigo,nombre,vigente_desde,vigente_hasta\n")
        for u in todos:
            fh.write(f"{u},{nombres[u]},{vig[u][0]},{vig[u][1]}\n")
    ruido = 0.004
    with open(os.path.join(PUB, "series.csv"), "w") as fh:
        fh.write("unidad,anio,valor\n")
        for t_i, t in enumerate(ANIOS):
            g = G[geo_de(t)]
            for u in sorted(g):
                val = X[list(g[u]), t_i].sum() * (1 + ruido * rng.standard_normal())
                fh.write(f"{u},{t},{val:.1f}\n")
    for k, filas in enumerate(tablas):
        with open(os.path.join(PUB, f"equivalencias_{CAMBIOS[k]}.csv"), "w") as fh:
            fh.write("origen,destino,fraccion\n")
            for f in sorted(filas, key=lambda f: (f["origen"], f["destino"])):
                if CAMBIOS[k] == eliminada["tabla"] and f["origen"] == eliminada["origen"] and f["destino"] == eliminada["destino"]:
                    continue
                es_clave = (CAMBIOS[k] == eliminada["tabla"] and f["origen"] == eliminada["origen"])
                if f["fraccion"] < 0.9999 and not es_clave and rng.random() < 0.35:
                    fr = ""
                else:
                    fr = f"{f['fraccion']:.4f}"
                fh.write(f"{f['origen']},{f['destino']},{fr}\n")
    # objetivos
    G3 = G[3]
    obj = []
    for u in sorted(G3):
        su = G3[u]
        for t_i, t in enumerate(ANIOS):
            if t >= 2018:
                continue
            g = G[geo_de(t)]
            if not any(s == su for s in g.values()):
                obj.append((u, int(t), float(X[list(su), t_i].sum())))
    unid = sorted({u for u, _, _ in obj})
    # receptor (o su descendiente actual) de la fila eliminada debe estar entre los objetivos
    rng.shuffle(unid)
    elegidas = set(unid[:14])
    rec = eliminada["destino"]
    for u in G3:
        if any(a in G3[u] for a in set().union(*[g.get(rec, set()) for g in G])):
            if u in {x for x, _, _ in obj}:
                elegidas.add(u)
    obj = [o for o in obj if o[0] in elegidas]
    with open(os.path.join(PUB, "objetivos.csv"), "w") as fh:
        fh.write("unidad,anio\n" + "".join(f"{u},{t}\n" for u, t, _ in obj))
    with open(os.path.join(AQUI, "objetivos_real.csv"), "w") as fh:
        fh.write("unidad,anio,valor\n" + "".join(f"{u},{t},{y:.6f}\n" for u, t, y in obj))
    json.dump({"y": {f"{u}|{t}": y for u, t, y in obj}, "sd": {f"{u}|{t}": 1e-6 * y for u, t, y in obj},
               "nota": "testigo: suma exacta de átomos"}, open(os.path.join(AQUI, "testigo.json"), "w"))
    np.savetxt(os.path.join(AQUI, "atomos_series.csv"), X, delimiter=",", fmt="%.4f")
    json.dump({"semilla": semilla, "n_atomos": nA, "cambios": CAMBIOS,
               "geografias": [{u: sorted(map(int, s)) for u, s in g.items()} for g in G],
               "fila_eliminada": eliminada, "n_objetivos": len(obj), "unidades_objetivo": sorted(elegidas),
               "ruido_medicion": ruido}, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    json.dump({"id": "E13", "familia": "series en geografías territoriales cambiantes", "clase": "estructura",
               "adversarial": False, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(os.path.join(RAIZ_PUB, "meta.json"), "w"), ensure_ascii=False, indent=1)
    enunciado(len(obj), len(elegidas))


def enunciado(n_obj, n_u):
    t = f"""# Problema E13 — Una serie en la geografía de hoy

Un territorio sintético se divide en unidades (nombres inventados) que cambiaron tres veces: las divisiones
vigentes fueron 2000–2005, 2006–2011, 2012–2017 y 2018–2025. En cada cambio algunas unidades se dividieron
(la unidad original desaparece y nacen otras), otras se fusionaron (nace una unidad nueva) y otras
intercambiaron territorio en sus bordes (conservan su código aunque cambió lo que abarcan). Que una unidad
conserve su código **no** garantiza que abarque lo mismo.

Hay una magnitud aditiva (por ejemplo, población) que se publicó cada año en la geografía vigente ese año.

- `unidades.csv`: `codigo,nombre,vigente_desde,vigente_hasta`.
- `series.csv`: `unidad,anio,valor` para cada unidad vigente en cada año 2000–2025 (error de medición
  aleatorio de aproximadamente 0,4 %).
- `equivalencias_2006.csv`, `equivalencias_2012.csv`, `equivalencias_2018.csv`: `origen,destino,fraccion`.
  Cada fila dice que parte del origen (geografía anterior) pasó al destino (geografía nueva);
  `fraccion` es la parte del valor del origen en el último año antes del cambio. Las tablas están
  **incompletas**: hay fracciones en blanco y puede faltar alguna fila.
- `objetivos.csv`: {n_obj} pares `unidad,anio` ({n_u} unidades de la geografía 2018–2025, años 2000–2017)
  para los que esa unidad no se publicó con su territorio actual.

## Tarea

Estima el valor de cada unidad objetivo, **con el territorio que tiene hoy**, en cada año pedido.

## Respuesta

Un JSON con tres claves:

- `"y"`: objeto con exactamente las {n_obj} claves `"UNIDAD|AÑO"` de `objetivos.csv` (por ejemplo
  `"T031|2004"`) y valores numéricos finitos.
- `"sd"`: objeto con las mismas claves; la desviación estándar (> 0) de tu incertidumbre en cada valor.
- `"nota"`: texto no vacío de hasta 600 caracteres: cómo reconstruiste las series. No se califica.

Ejemplo de forma (valores inventados): `{{"y": {{"T031|2004": 1234.5, …}}, "sd": {{"T031|2004": 50.0, …}}, "nota": "…"}}`

## Calificación

- ē = error relativo medio |y − verdad|/verdad en las {n_obj} celdas; q = exp(−ē/0,07).
- Se calcula además el CRPS gaussiano medio normalizado con tus `sd` (se registra, no entra en q).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo indica si el formato
  es válido. Cuenta el **último** envío válido.
"""
    open(os.path.join(PUB, "enunciado.md"), "w").write(t)


if __name__ == "__main__":
    main()
