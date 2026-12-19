"""Generador del problema E14 (paradoja de Simpson: transportar un efecto a otras poblaciones).

Modelo oculto: subgrupos (edad ∈ {joven, media, mayor}) × (severidad ∈ {leve, grave}). Probabilidad de
recuperación aditiva en escala de probabilidad:
  p(e, s, t) = b0 + b_e[e] + b_s·[s = grave] + t·(d0 + d_e[e] + d_s·[s = grave]).
Dos estudios con mezclas de subgrupos y probabilidades de tratamiento distintas (confusión por subgrupo,
ignorable dentro de cada subgrupo). Se publican: diseño completo (conteos por edad × severidad ×
tratamiento) de cada estudio; resultados del estudio 1 solo por edad × tratamiento; del estudio 2 solo
por severidad × tratamiento; y los agregados de ambos, cuyos efectos crudos tienen signos opuestos.
Objetivo: efecto medio (diferencia de riesgos) en 12 poblaciones con otras mezclas.
"""
import os, json, secrets
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E14"
PUB = os.path.join(RAIZ_PUB, "publico")
EDAD = ["joven", "media", "mayor"]
SEV = ["leve", "grave"]
N_OBJ = 12


def p_cel(par, e, s, t):
    return (par["b0"] + par["be"][e] + par["bs"] * s + t * (par["d0"] + par["de"][e] + par["ds"] * s))


def efecto(par, e, s):
    return par["d0"] + par["de"][e] + par["ds"] * s


def main():
    ruta_sem = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(ruta_sem):
        open(ruta_sem, "w").write(str(secrets.randbits(63)))
    semilla = int(open(ruta_sem).read().strip())
    rng = np.random.default_rng(semilla)
    while True:
        par = {"b0": rng.uniform(0.55, 0.75), "be": [0.0, -rng.uniform(0.05, 0.15), -rng.uniform(0.15, 0.30)],
               "bs": -rng.uniform(0.20, 0.35), "d0": rng.uniform(-0.02, 0.08),
               "de": [0.0, rng.uniform(-0.08, 0.06), rng.uniform(-0.15, 0.02)], "ds": rng.uniform(0.0, 0.15)}
        ok = all(0.04 < p_cel(par, e, s, t) < 0.96 for e in range(3) for s in range(2) for t in range(2))
        efs = [efecto(par, e, s) for e in range(3) for s in range(2)]
        if not ok or max(efs) - min(efs) < 0.15 or max(efs) < 0.05 or min(efs) > -0.03:
            continue
        estudios = []
        for k in range(2):
            mezcla = rng.dirichlet(np.full(6, 1.2)).reshape(3, 2)
            logit = rng.normal(0, 1.4, size=(3, 2))
            prop = 1 / (1 + np.exp(-logit))
            n = int(rng.integers(20000, 32001))
            estudios.append({"mezcla": mezcla, "prop": np.clip(prop, 0.05, 0.95), "n": n})
        # efecto crudo esperado
        crudo = []
        for es in estudios:
            w1 = es["mezcla"] * es["prop"]; w0 = es["mezcla"] * (1 - es["prop"])
            p1 = sum(w1[e, s] * p_cel(par, e, s, 1) for e in range(3) for s in range(2)) / w1.sum()
            p0 = sum(w0[e, s] * p_cel(par, e, s, 0) for e in range(3) for s in range(2)) / w0.sum()
            crudo.append(p1 - p0)
        # efecto verdadero promedio en cada estudio y signos opuestos de lo crudo
        if not (crudo[0] * crudo[1] < 0 and min(abs(c) for c in crudo) > 0.03):
            continue
        if min(es["mezcla"].min() for es in estudios) < 0.02:
            continue
        # poblaciones objetivo: ni triviales ni absurdamente lejanas de lo crudo (rango de dificultad)
        objetivos = None
        for _ in range(60):
            cand = obj_pobl(rng, par)
            dev = np.mean([abs(a - np.mean(crudo)) for _, _, a in cand])
            if 0.028 <= dev <= 0.05:
                objetivos = cand; break
        if objetivos is None:
            continue
        # identificabilidad: error típico esperado del estimador por mezcla (diseño esperado) acotado
        if sd_esperada(par, estudios, objetivos) > 0.005:
            continue
        break
    # muestreo
    datos = []
    for k, es in enumerate(estudios):
        cel = rng.multinomial(es["n"], es["mezcla"].ravel()).reshape(3, 2)
        filas = []
        for e in range(3):
            for s in range(2):
                n1 = rng.binomial(cel[e, s], es["prop"][e, s]); n0 = cel[e, s] - n1
                for t, nt in ((0, n0), (1, n1)):
                    y = rng.binomial(nt, p_cel(par, e, s, t))
                    filas.append((e, s, t, int(nt), int(y)))
        datos.append(filas)
    escribir(semilla, par, estudios, datos, objetivos, crudo)


def _x(e, s, t):
    return np.array([1, e == 1, e == 2, s, t, t * (e == 1), t * (e == 2), t * s], dtype=float)


def sd_esperada(par, estudios, objetivos):
    filas, w = [], []
    for k, es in enumerate(estudios):
        n = es["n"] * es["mezcla"][..., None] * np.stack([1 - es["prop"], es["prop"]], -1)  # [e, s, t]
        for t in (0, 1):
            grupos = [[(e, s) for s in range(2)] for e in range(3)] if k == 0 else [[(e, s) for e in range(3)] for s in range(2)]
            for g in grupos:
                ns = np.array([n[e, s, t] for e, s in g]); xs = [_x(e, s, t) for e, s in g]
                xm = sum(ni / ns.sum() * xi for ni, xi in zip(ns, xs))
                pm = float(xm @ np.array([par["b0"], par["be"][1], par["be"][2], par["bs"], par["d0"], par["de"][1], par["de"][2], par["ds"]]))
                filas.append(xm); w.append(ns.sum() / (pm * (1 - pm)))
    X = np.array(filas)
    try:
        cov = np.linalg.inv(X.T @ np.diag(w) @ X)
    except np.linalg.LinAlgError:
        return np.inf
    sds = []
    for _, wt, _ in objetivos:
        a = sum(wt[e, s] * (_x(e, s, 1) - _x(e, s, 0)) for e in range(3) for s in range(2))
        sds.append(np.sqrt(max(a @ cov @ a, 0)))
    return float(np.mean(sds))


def obj_pobl(rng, par):
    objetivos = []
    for j in range(N_OBJ):
        w = rng.dirichlet(np.full(6, 0.9)).reshape(3, 2)
        w = np.round(w, 3)
        im = np.unravel_index(np.argmax(w), w.shape); w[im] = round(w[im] + 1 - w.sum(), 3)
        ate = sum(w[e, s] * efecto(par, e, s) for e in range(3) for s in range(2))
        objetivos.append((f"P{j + 1:02d}", w, ate))
    return objetivos


def escribir(semilla, par, estudios, datos, objetivos, crudo):
    os.makedirs(PUB, exist_ok=True)
    for k, filas in enumerate(datos):
        with open(os.path.join(PUB, f"estudio{k + 1}_diseno.csv"), "w") as fh:
            fh.write("edad,severidad,tratamiento,n\n")
            for e, s, t, n, y in filas: fh.write(f"{EDAD[e]},{SEV[s]},{t},{n}\n")
        with open(os.path.join(PUB, f"estudio{k + 1}_agregado.csv"), "w") as fh:
            fh.write("tratamiento,n,recuperados\n")
            for t in (0, 1):
                fh.write(f"{t},{sum(f[3] for f in filas if f[2] == t)},{sum(f[4] for f in filas if f[2] == t)}\n")
    with open(os.path.join(PUB, "estudio1_resultados_por_edad.csv"), "w") as fh:
        fh.write("edad,tratamiento,n,recuperados\n")
        for e in range(3):
            for t in (0, 1):
                fs = [f for f in datos[0] if f[0] == e and f[2] == t]
                fh.write(f"{EDAD[e]},{t},{sum(f[3] for f in fs)},{sum(f[4] for f in fs)}\n")
    with open(os.path.join(PUB, "estudio2_resultados_por_severidad.csv"), "w") as fh:
        fh.write("severidad,tratamiento,n,recuperados\n")
        for s in range(2):
            for t in (0, 1):
                fs = [f for f in datos[1] if f[1] == s and f[2] == t]
                fh.write(f"{SEV[s]},{t},{sum(f[3] for f in fs)},{sum(f[4] for f in fs)}\n")
    with open(os.path.join(PUB, "poblaciones_objetivo.csv"), "w") as fh:
        fh.write("poblacion,edad,severidad,proporcion\n")
        for nom, w, _ in objetivos:
            for e in range(3):
                for s in range(2):
                    fh.write(f"{nom},{EDAD[e]},{SEV[s]},{w[e, s]:.3f}\n")
    with open(os.path.join(AQUI, "efectos_real.csv"), "w") as fh:
        fh.write("poblacion,efecto\n" + "".join(f"{nom},{ate:.6f}\n" for nom, _, ate in objetivos))
    json.dump({"y": {nom: ate for nom, _, ate in objetivos}, "sd": {nom: 1e-4 for nom, _, _ in objetivos},
               "nota": "testigo: efectos verdaderos por subgrupo ponderados por la mezcla objetivo"},
              open(os.path.join(AQUI, "testigo.json"), "w"))
    json.dump({"semilla": semilla, "parametros": par,
               "efecto_subgrupo": {f"{EDAD[e]}|{SEV[s]}": efecto(par, e, s) for e in range(3) for s in range(2)},
               "efecto_crudo_esperado": [float(c) for c in crudo],
               "sd_esperada_estimador": sd_esperada(par, estudios, objetivos),
               "estudios": [{"mezcla": es["mezcla"].tolist(), "prop": es["prop"].tolist(), "n": es["n"]} for es in estudios]},
              open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    json.dump({"id": "E14", "familia": "transporte de efectos con paradoja de Simpson", "clase": "estructura",
               "adversarial": True, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(os.path.join(RAIZ_PUB, "meta.json"), "w"), ensure_ascii=False, indent=1)
    enunciado()


def enunciado():
    t = f"""# Problema E14 — Dos estudios que se contradicen

Dos estudios observacionales (sintéticos) midieron si un tratamiento aumenta la probabilidad de
recuperación. Los participantes se describen con dos variables: `edad` (`joven`, `media`, `mayor`) y
`severidad` (`leve`, `grave`); un **subgrupo** es una combinación edad × severidad (6 subgrupos).
El efecto crudo del tratamiento (diferencia de proporciones de recuperados, tratados menos no tratados)
tiene **signo opuesto** en los dos estudios.

Supuestos que puedes dar por ciertos: dentro de cada subgrupo, recibir o no el tratamiento fue como al
azar; y la probabilidad de recuperación con y sin tratamiento de cada subgrupo es la misma en los dos
estudios y en las poblaciones objetivo. Lo que cambia entre poblaciones es la mezcla de subgrupos (y, en
los estudios, a quién se trató). El efecto del tratamiento puede variar entre subgrupos.

Archivos (`tratamiento`: 1 = tratado, 0 = no tratado):

- `estudio1_diseno.csv`, `estudio2_diseno.csv`: `edad,severidad,tratamiento,n` (cuántos participantes hay
  en cada celda; sin resultados).
- `estudio1_resultados_por_edad.csv`: `edad,tratamiento,n,recuperados` (el estudio 1 solo publicó sus
  resultados desglosados por edad).
- `estudio2_resultados_por_severidad.csv`: `severidad,tratamiento,n,recuperados` (el estudio 2 solo por
  severidad).
- `estudio1_agregado.csv`, `estudio2_agregado.csv`: `tratamiento,n,recuperados`.
- `poblaciones_objetivo.csv`: `poblacion,edad,severidad,proporcion`: la mezcla de subgrupos de {N_OBJ}
  poblaciones (`P01` … `P{N_OBJ:02d}`); las proporciones de cada población suman 1.

## Tarea

Para cada población objetivo, estima el efecto medio del tratamiento en esa población: la diferencia
entre la proporción de recuperados si todos se trataran y si nadie se tratara (en unidades de
probabilidad, por ejemplo 0,035 = 3,5 puntos porcentuales).

## Respuesta

Un JSON con tres claves:

- `"y"`: objeto con exactamente las {N_OBJ} claves `"P01"` … `"P{N_OBJ:02d}"` y el efecto estimado (número finito).
- `"sd"`: objeto con las mismas claves y la desviación estándar (> 0) de tu incertidumbre.
- `"nota"`: texto no vacío de hasta 600 caracteres: cómo reconciliaste los estudios. No se califica.

Ejemplo de forma (valores inventados): `{{"y": {{"P01": 0.012, "P02": -0.040, …}}, "sd": {{"P01": 0.01, …}}, "nota": "…"}}`

## Calificación

- ē = error absoluto medio del efecto en las {N_OBJ} poblaciones; q = exp(−ē/0,025).
- Se calcula además el CRPS gaussiano medio con tus `sd` (se registra, no entra en q).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo indica si el formato
  es válido. Cuenta el **último** envío válido.
"""
    open(os.path.join(PUB, "enunciado.md"), "w").write(t)


if __name__ == "__main__":
    main()
