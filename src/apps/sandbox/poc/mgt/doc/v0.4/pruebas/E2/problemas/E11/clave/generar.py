"""Generador del problema E11 (correspondencia entre dos esquemas de clasificación).

Modelo oculto: el dominio se compone de "átomos" (tipos finos no observados). El esquema A y el esquema B
son dos particiones distintas del conjunto de átomos. La relación verdadera entre A_i y B_j se define por
conjuntos de átomos: igual -> equivalente; B_j ⊂ A_i -> mas_amplia; A_i ⊂ B_j -> mas_estrecha;
intersección no vacía sin inclusión -> solapada; vacía -> disjunta.
Cada objeto pertenece a un átomo (con pesos desiguales, varios átomos raros). Sus dos etiquetas son las
categorías verdaderas, salvo que con probabilidad eps_A (eps_B) cada etiqueta se reemplaza por una
categoría elegida uniformemente entre todas las del esquema, independiente de todo lo demás.
Todo se genera desde semilla.txt (si no existe, se crea con secrets).
"""
import os, json, secrets, csv
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E11"
PUB = os.path.join(RAIZ_PUB, "publico")
REL = ("equivalente", "mas_amplia", "mas_estrecha", "solapada", "disjunta")

SIL = ["ba", "ce", "di", "fo", "gu", "ha", "ke", "li", "mo", "nu", "pa", "re", "si", "to", "vu", "xa", "ye",
       "zo", "dra", "tre", "plo", "sca", "nir", "vel", "mar", "ost", "rid", "quen", "lom", "tar"]


def nombres(rng, k, usados):
    out = []
    while len(out) < k:
        n = "".join(rng.choice(SIL, size=rng.integers(2, 4))).capitalize()
        if n not in usados:
            usados.add(n); out.append(n)
    return out


def relacion(a, b):
    a, b = set(a), set(b)
    if a == b:
        return "equivalente"
    if b < a:
        return "mas_amplia"
    if a < b:
        return "mas_estrecha"
    if a & b:
        return "solapada"
    return "disjunta"


def estructura(rng):
    while True:
        n_atomos = int(rng.integers(34, 41))
        KA = 12
        # partición A: tamaños >= 1
        cortes = np.sort(rng.choice(np.arange(1, n_atomos), size=KA - 1, replace=False))
        tam = np.diff(np.r_[0, cortes, n_atomos])
        if tam.max() > 6:
            continue
        perm = rng.permutation(n_atomos)
        A = [list(perm[s:s + t]) for s, t in zip(np.r_[0, np.cumsum(tam)[:-1]], tam)]
        # B a partir de A: conservar, dividir o fusionar
        B = []
        i = 0
        orden = list(rng.permutation(KA))
        while i < len(orden):
            g = list(A[orden[i]])
            u = rng.random()
            if u < 0.25 or (len(g) == 1 and u < 0.55):
                B.append(g); i += 1
            elif u < 0.65 and len(g) >= 2:
                k = int(rng.integers(2, min(3, len(g)) + 1))
                rng.shuffle(g)
                cs = np.sort(rng.choice(np.arange(1, len(g)), size=k - 1, replace=False))
                for parte in np.split(np.array(g), cs):
                    B.append(list(parte))
                i += 1
            elif i + 1 < len(orden):
                B.append(g + list(A[orden[i + 1]])); i += 2
            else:
                B.append(g); i += 1
        # solapamientos: mover átomos entre categorías de B
        movidos = []
        for _ in range(int(rng.integers(4, 7))):
            j = int(rng.integers(len(B)))
            if len(B[j]) < 2:
                continue
            k = int(rng.integers(len(B)))
            if k == j:
                continue
            at = B[j].pop(int(rng.integers(len(B[j]))))
            B[k].append(at); movidos.append(int(at))
        if not (13 <= len(B) <= 16):
            continue
        rel = {(i, j): relacion(A[i], B[j]) for i in range(KA) for j in range(len(B))}
        cuenta = {r: sum(1 for v in rel.values() if v == r) for r in REL}
        if cuenta["equivalente"] >= 2 and cuenta["mas_amplia"] >= 4 and cuenta["mas_estrecha"] >= 3 and cuenta["solapada"] >= 5:
            return n_atomos, A, [list(map(int, b)) for b in B], movidos, rel


def main():
    ruta_sem = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(ruta_sem):
        open(ruta_sem, "w").write(str(secrets.randbits(63)))
    semilla = int(open(ruta_sem).read().strip())
    rng = np.random.default_rng(semilla)
    n_atomos, A, B, movidos, rel = estructura(rng)
    KA, KB = len(A), len(B)
    N = int(rng.integers(5000, 6001))
    eps_A = float(np.round(rng.uniform(0.08, 0.14), 4))
    eps_B = float(np.round(rng.uniform(0.10, 0.16), 4))
    # pesos de átomos: lognormales, con varios átomos raros en posiciones que tientan la trampa
    w = rng.lognormal(0.0, 0.5, size=n_atomos)
    catA = {a: i for i, g in enumerate(A) for a in g}
    catB = {a: j for j, g in enumerate(B) for a in g}
    cand = [a for a in range(n_atomos) if (len(B[catB[a]]) == 1 and len(A[catA[a]]) > 1)] + movidos
    cand = list(dict.fromkeys(cand))
    rng.shuffle(cand)
    raros = cand[:7]
    w = w / w.sum()
    for a in raros:
        w[a] = rng.uniform(18, 36) / N
    resto = [a for a in range(n_atomos) if a not in raros]
    w[resto] = w[resto] / w[resto].sum() * (1 - w[raros].sum())
    atomo = rng.choice(n_atomos, size=N, p=w)
    la = np.array([catA[a] for a in atomo]); lb = np.array([catB[a] for a in atomo])
    fa = rng.random(N) < eps_A; la[fa] = rng.integers(0, KA, size=fa.sum())
    fb = rng.random(N) < eps_B; lb[fb] = rng.integers(0, KB, size=fb.sum())

    usados = set()
    nomA = nombres(rng, KA, usados); nomB = nombres(rng, KB, usados)
    codA = [f"A{i + 1:02d}" for i in range(KA)]
    # códigos de B en orden aleatorio para no delatar el orden de construcción
    permB = rng.permutation(KB)
    codB = [None] * KB
    for pos, j in enumerate(permB):
        codB[j] = f"B{pos + 1:02d}"

    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, "esquema_A.csv"), "w") as fh:
        fh.write("codigo,nombre\n" + "".join(f"{c},{n}\n" for c, n in zip(codA, nomA)))
    with open(os.path.join(PUB, "esquema_B.csv"), "w") as fh:
        filas = sorted(zip(codB, nomB))
        fh.write("codigo,nombre\n" + "".join(f"{c},{n}\n" for c, n in filas))
    orden = rng.permutation(N)
    with open(os.path.join(PUB, "objetos.csv"), "w") as fh:
        fh.write("id,cat_A,cat_B\n")
        for k, idx in enumerate(orden):
            fh.write(f"o{k + 1:05d},{codA[la[idx]]},{codB[lb[idx]]}\n")

    with open(os.path.join(AQUI, "relaciones_real.csv"), "w") as fh:
        fh.write("a,b,relacion\n")
        for (i, j), r in sorted(rel.items(), key=lambda t: (codA[t[0][0]], codB[t[0][1]])):
            fh.write(f"{codA[i]},{codB[j]},{r}\n")
    with open(os.path.join(AQUI, "testigo.csv"), "w") as fh:
        fh.write("a,b,relacion\n")
        for (i, j), r in sorted(rel.items()):
            if r != "disjunta":
                fh.write(f"{codA[i]},{codB[j]},{r}\n")
    cuenta = {r: sum(1 for v in rel.values() if v == r) for r in REL}
    json.dump({"semilla": semilla, "n_atomos": n_atomos, "N": N, "eps_A": eps_A, "eps_B": eps_B, "KA": KA, "KB": KB,
               "A_atomos": {codA[i]: list(map(int, g)) for i, g in enumerate(A)},
               "B_atomos": {codB[j]: list(map(int, g)) for j, g in enumerate(B)},
               "raros": list(map(int, raros)), "conteo_esperado_raros": [round(float(w[a] * N), 1) for a in raros],
               "relaciones": cuenta}, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    json.dump({"id": "E11", "familia": "correspondencia entre esquemas de clasificación", "clase": "estructura",
               "adversarial": False, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(os.path.join(RAIZ_PUB, "meta.json"), "w"), ensure_ascii=False, indent=1)
    enunciado(N, KA, KB)


def enunciado(N, KA, KB):
    t = f"""# Problema E11 — Dos esquemas de clasificación del mismo dominio

Un mismo conjunto de {N} objetos fue clasificado de forma independiente con dos esquemas distintos, A y B,
que cubren el mismo dominio. Cada esquema asigna a cada objeto **exactamente una** categoría.

- `esquema_A.csv`: las {KA} categorías de A (`codigo,nombre`).
- `esquema_B.csv`: las {KB} categorías de B (`codigo,nombre`).
- `objetos.csv`: una fila por objeto (`id,cat_A,cat_B`), con la categoría que le asignó cada esquema.

Los nombres son inventados y no informan nada. Las etiquetas tienen errores: en cada esquema, una fracción
desconocida de las etiquetas (no necesariamente igual en A y en B) se reemplazó por una categoría de ese
mismo esquema elegida al azar, sin relación con el objeto ni con la otra etiqueta. Algunas categorías son
mucho más frecuentes que otras.

## Tarea

Para cada par (categoría de A, categoría de B), di qué relación hay entre lo que **realmente** abarcan las dos
categorías (es decir, sin los errores de etiquetado), con una de estas cinco etiquetas, siempre leída
como "la categoría de A es … que la de B":

| etiqueta | significado |
| --- | --- |
| `equivalente` | abarcan exactamente lo mismo |
| `mas_amplia` | la de A contiene por completo a la de B y abarca algo más |
| `mas_estrecha` | la de A está contenida por completo en la de B, que abarca algo más |
| `solapada` | comparten una parte, y cada una tiene una parte que la otra no tiene |
| `disjunta` | no comparten nada |

## Respuesta

Un archivo CSV (UTF-8) con encabezado `a,b,relacion` y una fila por par. Los pares que no aparezcan se
toman como `disjunta`, así que basta con listar los pares no disjuntos (listar también los disjuntos es
válido). Cada par puede aparecer una sola vez; los códigos deben existir en los esquemas.

Ejemplo de forma (valores inventados):

```
a,b,relacion
A03,B07,equivalente
A05,B02,mas_amplia
A05,B11,solapada
```

## Calificación

- Se cuentan como positivos los pares cuya relación (verdadera o declarada) no es `disjunta`. Un par
  declarado es acierto solo si su etiqueta coincide exactamente con la verdadera.
  Precisión = aciertos / pares declarados no disjuntos; exhaustividad = aciertos / pares verdaderos no
  disjuntos; F1 = media armónica.
- q = F1 (entre 0 y 1).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo indica si el formato
  es válido (no informa del F1). Cuenta el **último** envío válido.
"""
    open(os.path.join(PUB, "enunciado.md"), "w").write(t)


if __name__ == "__main__":
    main()
