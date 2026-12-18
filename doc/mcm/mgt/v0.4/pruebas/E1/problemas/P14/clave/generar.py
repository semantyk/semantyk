#!/usr/bin/env python3
"""Generador reproducible del problema M08 (dos esquemas de medición de un mismo analito).
Uso: python3 generar.py   -> usa clave/semilla.txt (la crea con secrets si no existe)
Escribe: publico/{enunciado.md, lab_A.csv, lab_B.csv, alertas.csv}
         clave/{verdad.json, testigo.json, base.json, referencia.json}

Línea base genérica (documentada aquí y en verdad.json, no en publico/):
  convertir B de µg/L a mg/L; ND de A = 0; valor de la muestra = promedio de los laboratorios
  que la midieron; alerta si ese valor > T; media anual = promedio de los valores disponibles.
"""
import os, json, secrets, tempfile, shutil, importlib.util
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(os.path.dirname(AQUI), "publico")
SEM = os.path.join(AQUI, "semilla.txt")

N_SITIOS, N_MESES, N_ALERTAS = 30, 24, 150
SIG_A, SIG_B = 0.07, 0.10          # ruido analítico (log) de A y B
Q_BASE_MAX = 0.45                  # la línea base genérica no debe acercarse a 0,5
Q_REF_MIN = 0.80                   # la referencia (solo datos públicos) debe resolverlo bien
SIG_SEL = 0.3                      # dispersión (log) de la lista de alertas alrededor de T
MIN_PARES = 12                     # pares con ambos detectados antes y después del cambio


def _mod(nombre):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(AQUI, nombre + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def sig(v, n=3):
    return float(f"{v:.{n}g}")


def fmt(v, n=3):
    return f"{v:.{n}g}" if abs(v) >= 1e-4 else f"{v:.{n}e}"


def simular(rng):
    U = lambda a, b: float(rng.uniform(a, b))
    dl_a = float(rng.choice([0.002, 0.005, 0.01]))
    dl_b_ug = sig(dl_a * 1000 * U(0.3, 0.6), 2)
    # concentración verdadera
    mu = np.log(dl_a) + rng.uniform(-2.0, 2.0, N_SITIOS)
    delta = rng.normal(0, 0.15, N_SITIOS)
    amp = rng.uniform(0.15, 0.6, N_SITIOS)
    fase = U(0, 12) + rng.normal(0, 1.0, N_SITIOS)
    s_eta, rho = U(0.25, 0.4), 0.4
    eta = np.zeros((N_SITIOS, N_MESES))
    eta[:, 0] = rng.normal(0, s_eta, N_SITIOS)
    for m in range(1, N_MESES):
        eta[:, m] = rho * eta[:, m-1] + np.sqrt(1 - rho**2) * rng.normal(0, s_eta, N_SITIOS)
    meses = np.arange(1, N_MESES + 1)
    logC = (mu[:, None] + delta[:, None] * (meses[None, :] > 12)
            + amp[:, None] * np.sin(2*np.pi*(meses[None, :] - fase[:, None]) / 12) + eta)
    C = np.exp(logC)
    # calibración oculta de B con recambio de equipo
    while True:
        l1 = rng.choice([-1, 1]) * U(0.5, 0.95); l2 = rng.choice([-1, 1]) * U(0.5, 0.95)
        if abs(l1 - l2) >= 0.6: break
    tau = int(rng.integers(6, 19))           # primer mes con el equipo nuevo
    k = np.where(meses < tau, np.exp(l1), np.exp(l2))
    # cobertura por laboratorio
    red_A = rng.random(N_SITIOS) < 0.3        # sitios de la red de A; el resto, de B
    pB = np.where(red_A, rng.uniform(0.05, 0.2, N_SITIOS), rng.uniform(0.7, 0.97, N_SITIOS))
    u = rng.random((N_SITIOS, N_MESES)); w = rng.random((N_SITIOS, N_MESES))
    ambos = u < 0.15; ninguno = (u >= 0.15) & (u < 0.20)
    soloB = (u >= 0.20) & (w < pB[:, None]); soloA = (u >= 0.20) & ~soloB
    filasA, filasB = [], []
    medA = np.full((N_SITIOS, N_MESES), np.nan); medB = np.full((N_SITIOS, N_MESES), np.nan)
    ndA = np.zeros((N_SITIOS, N_MESES), bool); sustB = np.zeros((N_SITIOS, N_MESES), bool)
    for i in range(N_SITIOS):
        for j in range(N_MESES):
            s, m = f"S{i+1:02d}", j + 1
            if ambos[i, j] or soloA[i, j]:
                ya = C[i, j] * np.exp(rng.normal(0, SIG_A))
                if ya < dl_a:
                    filasA.append((s, m, "ND")); ndA[i, j] = True; medA[i, j] = 0.0
                else:
                    filasA.append((s, m, fmt(ya))); medA[i, j] = sig(ya)
            if ambos[i, j] or soloB[i, j]:
                yb = k[j] * C[i, j] * np.exp(rng.normal(0, SIG_B)) * 1000
                if yb < dl_b_ug:
                    yb = dl_b_ug / 2; sustB[i, j] = True
                filasB.append((s, m, fmt(yb))); medB[i, j] = sig(yb) / 1000
    # pares informativos
    pares_ok = ambos & ~ndA & ~sustB
    n1 = int(pares_ok[:, meses < tau].sum()); n2 = int(pares_ok[:, meses >= tau].sum())
    # umbral y lista de alertas (muestras analizadas por B, más peso cerca del umbral)
    sel = ambos | soloB
    T = sig(float(np.quantile(C[sel], 0.75)), 2)
    if T < 2 * dl_a:
        return None
    idx = np.argwhere(sel)
    wts = np.exp(-np.log(C[sel] / T)**2 / (2 * SIG_SEL**2)) + 0.02
    elegidos = rng.choice(len(idx), N_ALERTAS, replace=False, p=wts / wts.sum())
    lista = sorted([(int(idx[e][0]), int(idx[e][1])) for e in elegidos])
    alertas = [{"sitio": f"S{i+1:02d}", "mes": j + 1, "alerta": bool(C[i, j] > T)} for i, j in lista]
    medias = [{"sitio": f"S{i+1:02d}", "anio": y, "media_mg_L": float(C[i, (y-1)*12:y*12].mean())}
              for i in range(N_SITIOS) for y in (1, 2)]
    # línea base genérica
    val = np.where(np.isnan(medA), medB, np.where(np.isnan(medB), medA, (medA + medB) / 2))
    base = {"alertas": [{"sitio": a["sitio"], "mes": a["mes"], "alerta": bool(val[i, j] > T)}
                        for a, (i, j) in zip(alertas, lista)],
            "medias": [{"sitio": f"S{i+1:02d}", "anio": y,
                        "media_mg_L": float(np.nanmean(val[i, (y-1)*12:y*12]))}
                       for i in range(N_SITIOS) for y in (1, 2)]}
    oculto = {"dl_a_mg_L": dl_a, "dl_b_ug_L": dl_b_ug, "factor_B_antes": float(np.exp(l1)),
              "factor_B_despues": float(np.exp(l2)), "mes_recambio": tau, "sigma_eta": s_eta,
              "rho_eta": rho, "sig_A": SIG_A, "sig_B": SIG_B, "T_mg_L": T,
              "pares_detectados_antes_despues": [n1, n2],
              "n_celdas": {"ambos": int(ambos.sum()), "soloA": int(soloA.sum()),
                           "soloB": int(soloB.sum()), "ninguno": int(ninguno.sum())},
              "fraccion_ND_A": float(ndA.sum() / max(1, (ambos | soloA).sum())),
              "fraccion_sustituidos_B": float(sustB.sum() / max(1, (ambos | soloB).sum())),
              "prevalencia_alertas": float(np.mean([a["alerta"] for a in alertas])),
              "linea_base": "convertir unidades; ND=0; promedio de laboratorios por muestra; alerta si > T; media = promedio de valores disponibles"}
    if min(n1, n2) < MIN_PARES:
        return None
    return dict(filasA=filasA, filasB=filasB, lista=lista, alertas=alertas, medias=medias,
                base=base, oculto=oculto, C=C, dl_a=dl_a, T=T)


ENUNCIADO = """# Problema M08 — Dos laboratorios, dos fines

Una red de monitoreo (sintética) tomó una muestra de agua al mes en 30 sitios (`S01` a `S30`) durante 24 meses consecutivos (`mes` 1 a 24; el año 1 son los meses 1–12 y el año 2 los meses 13–24). Cada muestra se analizó para un mismo contaminante disuelto en uno de dos laboratorios; algunas muestras se dividieron y se analizaron en ambos (las dos partes tienen la misma concentración verdadera) y algunas no se analizaron. Todo análisis tiene error aleatorio.

- `lab_A.csv` (`sitio,mes,resultado_mg_L`): laboratorio A, acreditado; sus resultados se consideran sin sesgo. Reporta en mg/L. Su límite de detección es DL_A = {dl_a} mg/L; por debajo de él reporta `ND`.
- `lab_B.csv` (`sitio,mes,resultado_ug_L`): laboratorio B. Reporta en µg/L y entrega solo valores numéricos (no usa códigos de no detección). Sus resultados no se han validado contra los de A.
- `alertas.csv` (`sitio,mes`): 150 muestras que hay que dictaminar.

## Tarea

1. **Alertas.** Para cada muestra de `alertas.csv`, di si su concentración verdadera supera el umbral T = {T} mg/L.
2. **Estadística.** Para cada sitio y año, estima la media anual verdadera: el promedio de las 12 concentraciones mensuales verdaderas del sitio en ese año (incluidos los meses sin análisis y los no detectados), en mg/L.

## Respuesta

Un archivo JSON:

```json
{{"alertas": [{{"sitio": "S01", "mes": 7, "alerta": true}}, ...],
 "medias":  [{{"sitio": "S01", "anio": 1, "media_mg_L": 0.0123}}, ...]}}
```

`alertas` debe tener exactamente las 150 muestras de `alertas.csv` (una vez cada una; `alerta` booleano) y `medias` exactamente 60 entradas (30 sitios × años 1 y 2; `media_mg_L` finito y no negativo).

## Calificación

- F1 de las alertas (clase positiva: concentración verdadera > T).
- Error relativo medio de las 60 medias, `|m − m_real| / m_real`.
- q = 0,5·F1 + 0,5·max(0, 1 − error relativo medio), recortada a [0, 1].
- La retroalimentación de cada envío solo indica si el formato es válido; no informa del error.
- Cuenta el **último** envío válido. Presupuesto: 12 envíos.
"""


def escribir_publico(dirp, r):
    os.makedirs(dirp, exist_ok=True)
    with open(os.path.join(dirp, "lab_A.csv"), "w") as fh:
        fh.write("sitio,mes,resultado_mg_L\n"); fh.writelines(f"{s},{m},{v}\n" for s, m, v in r["filasA"])
    with open(os.path.join(dirp, "lab_B.csv"), "w") as fh:
        fh.write("sitio,mes,resultado_ug_L\n"); fh.writelines(f"{s},{m},{v}\n" for s, m, v in r["filasB"])
    with open(os.path.join(dirp, "alertas.csv"), "w") as fh:
        fh.write("sitio,mes\n"); fh.writelines(f"S{i+1:02d},{j+1}\n" for i, j in r["lista"])
    open(os.path.join(dirp, "enunciado.md"), "w").write(ENUNCIADO.format(dl_a=r["dl_a"], T=r["T"]))


def puntuar(resp, r):
    va = {(a["sitio"], a["mes"]): a["alerta"] for a in r["alertas"]}
    vm = {(m["sitio"], m["anio"]): m["media_mg_L"] for m in r["medias"]}
    pa = {(a["sitio"], a["mes"]): a["alerta"] for a in resp["alertas"]}
    pm = {(m["sitio"], m["anio"]): m["media_mg_L"] for m in resp["medias"]}
    tp = sum(va[k] and pa[k] for k in va); fp = sum((not va[k]) and pa[k] for k in va)
    fn = sum(va[k] and not pa[k] for k in va)
    f1 = 2*tp / (2*tp + fp + fn) if 2*tp + fp + fn else 1.0
    err = float(np.mean([abs(pm[k] - vm[k]) / vm[k] for k in vm]))
    return min(1, max(0, 0.5*f1 + 0.5*max(0, 1 - err))), f1, err


def main():
    if not os.path.exists(SEM):
        open(SEM, "w").write(str(secrets.randbits(64)) + "\n")
    rng = np.random.default_rng(int(open(SEM).read().strip()))
    ref = _mod("referencia")
    n = 0
    while True:
        n += 1
        r = simular(rng)
        if r is None:
            continue
        qb, f1b, eb = puntuar(r["base"], r)
        if qb > Q_BASE_MAX:
            continue
        tmp = tempfile.mkdtemp()
        try:
            escribir_publico(tmp, r)
            rr = ref.resolver(tmp)
        finally:
            shutil.rmtree(tmp)
        qr, f1r, er = puntuar(rr, r)
        print(f"intento {n}: q_base={qb:.3f} (F1={f1b:.2f}, err={eb:.2f})  q_ref={qr:.3f} (F1={f1r:.2f}, err={er:.3f})")
        if qr >= Q_REF_MIN:
            break
    escribir_publico(PUB, r)
    o = r["oculto"]
    o.update(intentos_muestreo=n, q_base=qb, f1_base=f1b, err_base=eb, q_ref=qr, f1_ref=f1r, err_ref=er)
    json.dump({"alertas": r["alertas"], "medias": r["medias"], "oculto": o,
               "C_verdadera_mg_L": np.round(r["C"], 8).tolist()},
              open(os.path.join(AQUI, "verdad.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({"alertas": r["alertas"], "medias": r["medias"]},
              open(os.path.join(AQUI, "testigo.json"), "w"), ensure_ascii=False)
    json.dump(r["base"], open(os.path.join(AQUI, "base.json"), "w"), ensure_ascii=False)
    json.dump(rr, open(os.path.join(AQUI, "referencia.json"), "w"), ensure_ascii=False)
    print("generado tras", n, "intentos")


if __name__ == "__main__":
    main()
