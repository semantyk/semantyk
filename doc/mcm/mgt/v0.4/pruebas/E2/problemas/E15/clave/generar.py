"""Generador del problema E15 (dos vistas ruidosas de una red oculta).

Modelo oculto:
- Red verdadera: modelo de bloques estocástico con corrección de grado (n nodos, K comunidades),
  P(arista u–v) = min(1, θ_u θ_v ω[g_u, g_v]), θ lognormal.
- Vista 1: conserva cada arista verdadera con probabilidad p1 (pérdida al azar); sin aristas falsas.
- Vista 2: conserva cada arista verdadera con probabilidad p2 > p1 y agrega aristas falsas entre no
  aristas con probabilidad κ·(k_u k_v)^γ (k = grado verdadero): sesgo hacia pares de nodos de alto grado.
- Candidatos (clave oculta = cuáles son aristas verdaderas): todos los pares que están en exactamente una
  vista, más una muestra (independiente de la verdad) de pares que no están en ninguna vista pero tienen
  ≥ 2 vecinos comunes en la unión de las vistas.
- Referencia de la métrica: F1 del clasificador bayesiano con el modelo y los parámetros verdaderos
  (umbral que maximiza el F1 esperado). q = exp(−max(0, F1_ref − F1)/0,15).
"""
import os, json, secrets
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E15"
PUB = os.path.join(RAIZ_PUB, "publico")
ESCALA = 0.15


def f1_optimo(post, real):
    """Umbral que maximiza el F1 esperado según las probabilidades posteriores; devuelve (umbral, F1 real)."""
    orden = np.argsort(-post)
    ps = post[orden]
    tp_esp = np.cumsum(ps); k = np.arange(1, len(ps) + 1)
    f1_esp = 2 * tp_esp / (k + ps.sum())
    i = int(np.argmax(f1_esp))
    pred = np.zeros(len(post), bool); pred[orden[:i + 1]] = True
    tp = (pred & real).sum()
    f1 = 2 * tp / (pred.sum() + real.sum())
    return float(ps[i]), float(f1), pred


def posterior(pi, f, p1, p2, a, b):
    """P(verdadera | V1=a, V2=b) con previa pi y prob. de falsa f (todo vectorizado)."""
    l1 = np.where(a, p1, 1 - p1) * np.where(b, p2, 1 - p2)
    l0 = np.where(a, 0.0, 1.0) * np.where(b, f, 1 - f)
    return pi * l1 / np.maximum(pi * l1 + (1 - pi) * l0, 1e-300)


def main():
    ruta_sem = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(ruta_sem):
        open(ruta_sem, "w").write(str(secrets.randbits(63)))
    semilla = int(open(ruta_sem).read().strip())
    rng = np.random.default_rng(semilla)

    n = int(rng.integers(380, 441)); K = int(rng.integers(7, 11))
    tam = rng.dirichlet(np.full(K, 4.0)); g = rng.choice(K, size=n, p=tam)
    theta = rng.lognormal(0, 0.55, size=n)
    for c in range(K):
        m = g == c
        if m.any(): theta[m] /= theta[m].mean()
    # densidad media dentro y entre bloques
    nb = np.bincount(g, minlength=K).astype(float)
    k_in = rng.uniform(9, 13); k_out = rng.uniform(2.0, 3.5)
    omega = np.full((K, K), k_out / n)
    for c in range(K):
        omega[c, c] = k_in / max(nb[c], 1)
    P = np.minimum(1.0, theta[:, None] * theta[None, :] * omega[g][:, g])
    iu = np.triu_indices(n, 1)
    pi = P[iu]
    real = rng.random(len(pi)) < pi
    T = int(real.sum())
    kdeg = np.zeros(n)
    np.add.at(kdeg, iu[0][real], 1); np.add.at(kdeg, iu[1][real], 1)
    p1 = float(rng.uniform(0.50, 0.62)); p2 = float(rng.uniform(0.80, 0.90))
    gam = float(rng.uniform(0.9, 1.3))
    frac_falsas = float(rng.uniform(0.45, 0.65))
    w = (kdeg[iu[0]] * kdeg[iu[1]]) ** gam * (~real)
    kappa = frac_falsas * T / w.sum()
    f = np.minimum(1.0, kappa * (kdeg[iu[0]] * kdeg[iu[1]]) ** gam)
    v1 = real & (rng.random(len(pi)) < p1)
    v2 = (real & (rng.random(len(pi)) < p2)) | (~real & (rng.random(len(pi)) < f))
    # candidatos
    una = v1 ^ v2
    A = np.zeros((n, n), np.int32)
    union = v1 | v2
    A[iu[0][union], iu[1][union]] = 1; A = A + A.T
    cn = (A @ A)[iu]
    ninguna = np.where(~v1 & ~v2 & (cn >= 2))[0]
    n_ning = min(len(ninguna), int(0.25 * una.sum()))
    sel_ning = rng.choice(ninguna, size=n_ning, replace=False)
    cand = np.r_[np.where(una)[0], sel_ning]
    cand = cand[rng.permutation(len(cand))]
    post = posterior(pi[cand], f[cand], p1, p2, v1[cand], v2[cand])
    umbral, f1_ref, pred_ref = f1_optimo(post, real[cand])

    ids = [f"n{i:03d}" for i in rng.permutation(n)]  # etiquetas no ordenadas por comunidad
    os.makedirs(PUB, exist_ok=True)
    for nom, m in (("vista_1.csv", v1), ("vista_2.csv", v2)):
        with open(os.path.join(PUB, nom), "w") as fh:
            fh.write("u,v\n")
            for k in rng.permutation(np.where(m)[0]):
                fh.write(f"{ids[iu[0][k]]},{ids[iu[1][k]]}\n")
    with open(os.path.join(PUB, "candidatos.csv"), "w") as fh:
        fh.write("u,v\n" + "".join(f"{ids[iu[0][k]]},{ids[iu[1][k]]}\n" for k in cand))
    with open(os.path.join(AQUI, "candidatos_real.csv"), "w") as fh:
        fh.write("u,v,arista\n" + "".join(f"{ids[iu[0][k]]},{ids[iu[1][k]]},{int(real[k])}\n" for k in cand))
    with open(os.path.join(AQUI, "testigo.csv"), "w") as fh:
        fh.write("u,v\n" + "".join(f"{ids[iu[0][k]]},{ids[iu[1][k]]}\n" for k, pr in zip(cand, pred_ref) if pr))
    json.dump({"f1_ref": f1_ref, "escala": ESCALA}, open(os.path.join(AQUI, "referencia.json"), "w"))
    json.dump({"semilla": semilla, "n": n, "K": K, "aristas_reales": T, "p1": p1, "p2": p2, "gamma": gam,
               "kappa": kappa, "frac_falsas": frac_falsas, "k_in": k_in, "k_out": k_out,
               "n_v1": int(v1.sum()), "n_v2": int(v2.sum()), "n_v2_falsas": int((v2 & ~real).sum()),
               "n_candidatos": int(len(cand)), "n_cand_ninguna": int(n_ning),
               "positivos_en_candidatos": int(real[cand].sum()), "f1_ref": f1_ref, "umbral_ref": umbral,
               "comunidad": {ids[i]: int(g[i]) for i in range(n)}, "theta": {ids[i]: float(theta[i]) for i in range(n)},
               "omega": omega.tolist()}, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    json.dump({"id": "E15", "familia": "reconciliación de dos vistas ruidosas de una red", "clase": "estructura",
               "adversarial": False, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(os.path.join(RAIZ_PUB, "meta.json"), "w"), ensure_ascii=False, indent=1)
    enunciado(n, len(cand))


def enunciado(n, nc):
    t = f"""# Problema E15 — Dos vistas de una misma red

Hay una red no dirigida oculta (sintética) entre {n} nodos. Se tienen dos vistas de ella, obtenidas por
procedimientos distintos, y ninguna es fiel:

- `vista_1.csv`, `vista_2.csv`: aristas `u,v` observadas en cada vista.

Una de las vistas solo **pierde** aristas reales, al azar; la otra pierde menos, pero además **incluye
aristas que no existen**. No se dice cuál vista es cuál, ni las tasas, ni cómo se generaron las aristas
falsas. Los identificadores de los nodos no contienen información.

- `candidatos.csv`: {nc} pares `u,v` (cada par una vez; ninguno está en las dos vistas a la vez). Algunos
  están solo en una vista y otros en ninguna.

## Tarea

Di cuáles de los pares candidatos son aristas de la red verdadera.

## Respuesta

Un CSV (UTF-8) con encabezado `u,v` y una fila por cada par candidato que declares arista verdadera
(el orden de `u` y `v` dentro del par no importa). Los candidatos no listados se toman como "no arista".
Cada par puede aparecer una vez y debe estar en `candidatos.csv`.

Ejemplo de forma (valores inventados):

```
u,v
n012,n207
n150,n033
```

## Calificación

- F1 de tus pares declarados contra las aristas verdaderas entre los candidatos.
- F1_ref es el F1 que logra un clasificador de referencia (oculto) sobre esta misma instancia.
  q = exp(−max(0, F1_ref − F1)/0,15): igualar o superar a la referencia da q = 1.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo indica si el formato
  es válido. Cuenta el **último** envío válido.
"""
    open(os.path.join(PUB, "enunciado.md"), "w").write(t)


if __name__ == "__main__":
    main()
