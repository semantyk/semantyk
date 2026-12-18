"""Generador del problema E12 (resolución de entidades entre dos registros de personas sintéticas).

Modelo oculto:
- Universo de personas sintéticas con nombres y apellidos inventados (frecuencias tipo Zipf, nombres
  compuestos), familias (hermanos con mismos apellidos y municipio; gemelos con misma fecha), municipio.
- Registro A: subconjunto del universo; formato limpio (nombre, ap_paterno, ap_materno, fecha AAAA-MM-DD).
- Registro B: otro subconjunto con intersección; formato distinto (nombre, apellidos en un solo campo,
  fecha DD/MM/AAAA, municipio a veces abreviado), con erratas, iniciales, segundo nombre omitido,
  apellido materno omitido, errores de fecha y mudanzas.
- Familias "espejo": con cierta probabilidad una familia tiene otra con los apellidos en orden inverso
  (primos), en el mismo municipio; pocos nombres de pila y apellidos muy repetidos (homónimos).
- Transformaciones sistemáticas ocultas en B: en el lote L_INV (el más grande) el campo apellidos trae
  "materno paterno" en vez de "paterno materno" Y la fecha está en MM/DD/AAAA; en el lote L_FECHA
  (el segundo más grande) solo la fecha está en MM/DD/AAAA.
Todo se genera desde semilla.txt.
"""
import os, json, secrets
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E12"
PUB = os.path.join(RAIZ_PUB, "publico")
SIL_N = ["la", "mi", "ro", "sa", "te", "no", "vi", "da", "lu", "ce", "ma", "ri", "be", "to", "na", "el", "is", "an",
         "ga", "bri", "fe", "li", "pa", "so", "ju", "ra", "ve", "ni", "xi", "mar"]
SIL_A = ["gar", "zu", "men", "dol", "va", "rre", "ca", "tor", "bel", "que", "ro", "ga", "lin", "dez", "mos", "pe",
         "ria", "llo", "sar", "ne", "bra", "chu", "ta", "ve", "ran", "do", "ces", "ji", "mon", "les"]
SIL_M = ["te", "lo", "ma", "ris", "va", "nu", "co", "pal", "tla", "xo", "que", "ren", "bi", "sa", "tun", "go"]
PREF = ["San", "Santa", "Villa", "Puerto", "Real de", "Santo", "Valle de"]
ABREV = {"San": "S.", "Santa": "Sta.", "Villa": "V.", "Puerto": "Pto.", "Real de": "R. de", "Santo": "Sto.", "Valle de": "V. de"}
LETRAS = "abcdefghijlmnoprstuvz"


def palabras(rng, sil, k, lo, hi):
    out, vistos = [], set()
    while len(out) < k:
        w = "".join(rng.choice(sil, size=rng.integers(lo, hi + 1))).capitalize()
        if w not in vistos and len(w) >= 4:
            vistos.add(w); out.append(w)
    return out


def zipf_p(k, a):
    p = 1.0 / np.arange(1, k + 1) ** a
    return p / p.sum()


def errata(rng, s):
    if len(s) < 3:
        return s
    s = list(s); i = int(rng.integers(1, len(s)))
    t = rng.random()
    if t < 0.35:
        s[i] = rng.choice(list(LETRAS))
    elif t < 0.6:
        del s[i]
    elif t < 0.8:
        s.insert(i, rng.choice(list(LETRAS)))
    elif i + 1 < len(s):
        s[i], s[i + 1] = s[i + 1], s[i]
    return "".join(s)


def main():
    ruta_sem = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(ruta_sem):
        open(ruta_sem, "w").write(str(secrets.randbits(63)))
    semilla = int(open(ruta_sem).read().strip())
    rng = np.random.default_rng(semilla)

    nombres = palabras(rng, SIL_N, 32, 2, 3)
    apellidos = palabras(rng, SIL_A, 40, 2, 3)
    raices = palabras(rng, SIL_M, 16, 2, 3)
    munis = []
    for r in raices:
        munis.append((f"{rng.choice(PREF)} {r}") if rng.random() < 0.6 else r)
    pn, pa, pm = zipf_p(len(nombres), 1.0), zipf_p(len(apellidos), 1.0), zipf_p(len(munis), 0.6)

    # universo con familias
    U = []
    n_fam = 1600
    espejo = None
    for f in range(n_fam):
        if espejo is not None:
            ap1, ap2, mu = espejo; espejo = None
        else:
            ap1 = apellidos[rng.choice(len(apellidos), p=pa)]
            ap2 = apellidos[rng.choice(len(apellidos), p=pa)]
            mu = munis[rng.choice(len(munis), p=pm)]
            if ap1 != ap2 and rng.random() < 0.25:
                espejo = (ap2, ap1, mu)
        k = int(rng.choice([1, 1, 1, 2, 2, 3]))
        base = np.datetime64("1950-01-01") + np.timedelta64(int(rng.integers(0, 365 * 50)), "D")
        gemelos = rng.random() < 0.12 and k >= 2
        usados = set()
        for h in range(k):
            while True:
                nom = nombres[rng.choice(len(nombres), p=pn)]
                if rng.random() < 0.22:
                    nom2 = nombres[rng.choice(len(nombres), p=pn)]
                    if nom2 != nom:
                        nom = f"{nom} {nom2}"
                if nom not in usados:
                    usados.add(nom); break
            if gemelos and h == 1:
                fecha = U[-1]["fecha"]
            else:
                fecha = base + np.timedelta64(int(rng.integers(0, 365 * 9)), "D") if h > 0 else base
            U.append({"pid": len(U), "nombre": nom, "ap1": ap1, "ap2": ap2, "fecha": fecha, "muni": mu, "fam": f})
    nU = len(U)
    perm = rng.permutation(nU)
    nA = int(0.42 * nU); nAB = int(0.30 * nU); nB = int(0.44 * nU)
    idxA = perm[:nA]
    idxB = np.r_[perm[:nAB], perm[nA:nA + (nB - nAB)]]

    # registro A (limpio, con erratas leves)
    filasA = []
    for k, p in enumerate(rng.permutation(idxA)):
        P = U[p]
        nom, a1, a2 = P["nombre"], P["ap1"], P["ap2"]
        if rng.random() < 0.04: nom = errata(rng, nom)
        if rng.random() < 0.04: a1 = errata(rng, a1)
        if rng.random() < 0.04: a2 = errata(rng, a2)
        fecha = P["fecha"]
        if rng.random() < 0.02: fecha = fecha + np.timedelta64(int(rng.choice([-1, 1, -30, 30])), "D")
        filasA.append((f"a{k + 1:04d}", nom, a1, a2, str(fecha), P["muni"], int(p)))

    lotes = ["L1", "L2", "L3", "L4", "L5"]
    pl = rng.dirichlet(np.full(5, 8.0))
    orden_l = np.argsort(-pl)
    L_INV, L_FECHA = lotes[int(orden_l[0])], lotes[int(orden_l[1])]  # los dos lotes más grandes
    filasB = []
    for k, p in enumerate(rng.permutation(idxB)):
        P = U[p]
        lote = str(rng.choice(lotes, p=pl))
        nom, a1, a2 = P["nombre"], P["ap1"], P["ap2"]
        partes = nom.split(" ")
        if len(partes) > 1 and rng.random() < 0.35: nom = partes[0]
        elif rng.random() < 0.10: nom = nom[0] + "."
        if rng.random() < 0.10: nom = errata(rng, nom)
        if rng.random() < 0.10: a1 = errata(rng, a1)
        if rng.random() < 0.10: a2 = errata(rng, a2)
        if rng.random() < 0.12:
            ape = a1
        else:
            ape = f"{a2} {a1}" if lote == L_INV else f"{a1} {a2}"
        fecha = P["fecha"]
        u = rng.random()
        if u < 0.07: fecha = fecha + np.timedelta64(int(rng.choice([-2, -1, 1, 2])), "D")
        elif u < 0.11: fecha = fecha + np.timedelta64(int(rng.choice([-365, 365])), "D")
        y, m, d = str(fecha).split("-")
        fs = f"{m}/{d}/{y}" if lote in (L_FECHA, L_INV) else f"{d}/{m}/{y}"
        mu = P["muni"]
        if rng.random() < 0.08: mu = munis[rng.choice(len(munis), p=pm)]
        for pre, ab in ABREV.items():
            if mu.startswith(pre + " ") and rng.random() < 0.5:
                mu = ab + mu[len(pre):]
                break
        if rng.random() < 0.04: mu = errata(rng, mu)
        if rng.random() < 0.3: mu = mu.upper()
        filasB.append((f"b{k + 1:04d}", lote, nom, ape, fs, mu, int(p)))

    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, "registro_A.csv"), "w") as fh:
        fh.write("id_a,nombre,ap_paterno,ap_materno,fecha_nac,municipio\n")
        for f in filasA: fh.write(",".join(f[:6]) + "\n")
    with open(os.path.join(PUB, "registro_B.csv"), "w") as fh:
        fh.write("id_b,lote,nombre,apellidos,nacimiento,municipio\n")
        for f in filasB: fh.write(",".join(f[:6]) + "\n")
    pidA = {f[6]: f[0] for f in filasA}
    pares = sorted((pidA[f[6]], f[0]) for f in filasB if f[6] in pidA)
    with open(os.path.join(AQUI, "pares_real.csv"), "w") as fh:
        fh.write("id_a,id_b\n" + "".join(f"{a},{b}\n" for a, b in pares))
    with open(os.path.join(AQUI, "personas.csv"), "w") as fh:
        fh.write("pid,nombre,ap1,ap2,fecha,muni,fam\n")
        for P in U: fh.write(f"{P['pid']},{P['nombre']},{P['ap1']},{P['ap2']},{P['fecha']},{P['muni']},{P['fam']}\n")
    with open(os.path.join(AQUI, "mapa_registros.csv"), "w") as fh:
        fh.write("id,pid\n" + "".join(f"{f[0]},{f[6]}\n" for f in filasA) + "".join(f"{f[0]},{f[6]}\n" for f in filasB))
    json.dump({"semilla": semilla, "n_universo": nU, "n_A": len(filasA), "n_B": len(filasB), "n_pares": len(pares),
               "lotes_fecha_MMDD": [L_FECHA, L_INV], "lote_apellidos_invertidos": L_INV,
               "proporcion_lotes": dict(zip(lotes, np.round(pl, 3).tolist()))},
              open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    json.dump({"id": "E12", "familia": "resolución de entidades entre registros", "clase": "estructura",
               "adversarial": True, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(os.path.join(RAIZ_PUB, "meta.json"), "w"), ensure_ascii=False, indent=1)
    enunciado(len(filasA), len(filasB))


def enunciado(nA, nB):
    t = f"""# Problema E12 — Las mismas personas en dos registros

Dos oficinas llevan registros de personas (sintéticas; nombres y lugares inventados). Muchas personas
aparecen en ambos registros y otras solo en uno. Ningún registro tiene un identificador común.

- `registro_A.csv` ({nA} filas): `id_a,nombre,ap_paterno,ap_materno,fecha_nac,municipio`, con la fecha
  de nacimiento en formato `AAAA-MM-DD`.
- `registro_B.csv` ({nB} filas): `id_b,lote,nombre,apellidos,nacimiento,municipio`. En B los dos apellidos
  van en un solo campo y la fecha se documenta como `DD/MM/AAAA`. Los registros de B se capturaron en
  varios lotes (columna `lote`).

Los datos tienen los defectos habituales de una captura: erratas, nombres compuestos incompletos o
reducidos a una inicial, apellido materno omitido, abreviaturas y mayúsculas en el municipio, fechas con
algún error y personas que cambiaron de municipio. **Además, no todos los lotes se capturaron igual que lo
que dice la documentación.** Hay hermanos y gemelos (mismos apellidos, mismo municipio, fechas cercanas o
iguales) y nombres muy repetidos: dos registros parecidos no son necesariamente la misma persona.
Dentro de cada registro no hay personas duplicadas, así que cada `id_a` corresponde a lo más a un `id_b`
y viceversa.

## Tarea

Encuentra los pares `(id_a, id_b)` que son la misma persona.

## Respuesta

Un CSV (UTF-8) con encabezado `id_a,id_b` y una fila por par declarado. Cada `id_a` y cada `id_b` puede
aparecer a lo más una vez; los identificadores deben existir.

Ejemplo de forma (valores inventados):

```
id_a,id_b
a0007,b0311
a0120,b0002
```

## Calificación

- Precisión = pares correctos / pares declarados; exhaustividad = pares correctos / pares verdaderos;
  F1 = media armónica.
- q = exp(−(1 − F1)/0,20).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo indica si el formato
  es válido (no informa del F1). Cuenta el **último** envío válido.
"""
    open(os.path.join(PUB, "enunciado.md"), "w").write(t)


if __name__ == "__main__":
    main()
