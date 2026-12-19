"""Solución de referencia del problema M08: usa SOLO los archivos públicos.
Sirve para comprobar que el problema es resoluble con razonamiento cuidadoso (no es el testigo).

Pasos: (1) detectar el valor de sustitución de B (moda repetida) y tratarlo como censura;
(2) estimar en los pares el factor B/A y su punto de cambio (dos niveles); (3) corregir B;
(4) modelo lognormal por sitio (nivel por año + estacionalidad) con censura, ajustado por
máxima verosimilitud marginal en una malla de log C; (5) posterior de cada mes -> medias y P(C>T).
"""
import os, re, json
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import norm


def leer(pub):
    A = pd.read_csv(os.path.join(pub, "lab_A.csv"), dtype=str)
    B = pd.read_csv(os.path.join(pub, "lab_B.csv"), dtype=str)
    L = pd.read_csv(os.path.join(pub, "alertas.csv"), dtype=str)
    txt = open(os.path.join(pub, "enunciado.md"), encoding="utf-8").read()
    dl_a = float(re.search(r"DL_A\s*=\s*([0-9.,]+)", txt).group(1).replace(",", "."))
    T = float(re.search(r"T\s*=\s*([0-9.,]+)", txt).group(1).replace(",", "."))
    A["mes"] = A["mes"].astype(int); B["mes"] = B["mes"].astype(int); L["mes"] = L["mes"].astype(int)
    return A, B, L, dl_a, T


def resolver(pub):
    A, B, L, dl_a, T = leer(pub)
    A["nd"] = A["resultado_mg_L"].str.strip().str.upper() == "ND"
    A["v"] = np.where(A["nd"], np.nan, pd.to_numeric(A["resultado_mg_L"], errors="coerce"))
    B["v"] = pd.to_numeric(B["resultado_ug_L"]) / 1000.0
    v0 = B["v"].mode().iloc[0]                      # valor de sustitución (DL_B/2)
    B["cens"] = np.isclose(B["v"], v0)
    dl_b = 2 * v0
    # (2) factor y punto de cambio en pares con ambos detectados
    P = A.merge(B, on=["sitio", "mes"], suffixes=("_a", "_b"))
    P = P[~P["nd"] & ~P["cens"]]
    r = np.log(P["v_b"].values) - np.log(P["v_a"].values); mm = P["mes"].values
    mejor = None
    for tau in range(2, 25):
        i1, i2 = mm < tau, mm >= tau
        if i1.sum() < 3 or i2.sum() < 3:
            continue
        sse = ((r[i1] - r[i1].mean())**2).sum() + ((r[i2] - r[i2].mean())**2).sum()
        if mejor is None or sse < mejor[0]:
            mejor = (sse, tau, r[i1].mean(), r[i2].mean())
    _, tau, l1, l2 = mejor
    res = np.concatenate([r[mm < tau] - l1, r[mm >= tau] - l2])
    se = max(np.sqrt(np.var(res, ddof=2) / 2), 0.03)
    lk = np.where(B["mes"].values < tau, l1, l2)
    B["vc"] = B["v"] / np.exp(lk); B["lim"] = dl_b / np.exp(lk)

    sitios = sorted(set(A["sitio"]) | set(B["sitio"]))
    g = np.linspace(np.log(dl_a) - 7, np.log(max(A["v"].max(), B["vc"].max())) + 3, 700)
    dg = g[1] - g[0]
    lik = {}
    for s in sitios:
        M = np.ones((24, g.size))
        for _, f in A[A["sitio"] == s].iterrows():
            j = f["mes"] - 1
            M[j] *= norm.cdf((np.log(dl_a) - g) / se) if f["nd"] else norm.pdf((np.log(f["v"]) - g) / se) / se
        for _, f in B[B["sitio"] == s].iterrows():
            j = f["mes"] - 1
            M[j] *= norm.cdf((np.log(f["lim"]) - g) / se) if f["cens"] else norm.pdf((np.log(f["vc"]) - g) / se) / se
        lik[s] = M
    meses = np.arange(1, 25); anio = (meses > 12).astype(int)
    S, C = np.sin(2 * np.pi * meses / 12), np.cos(2 * np.pi * meses / 12)

    def media_prior(th):
        return np.array([th[0], th[1]])[anio] + th[2] * S + th[3] * C

    def nll(th, M, sh):
        mu = media_prior(th)
        pr = norm.pdf((g[None, :] - mu[:, None]) / sh) / sh
        return -np.sum(np.log(np.sum(pr * M, 1) * dg + 1e-300))

    def ajustar(sh):
        tot, th_s = 0.0, {}
        for s in sitios:
            M = lik[s]
            obs = np.argmax(M, 1); c0 = np.median(g[obs])
            o = minimize(nll, [c0, c0, 0.0, 0.0], args=(M, sh), method="Nelder-Mead",
                         options={"xatol": 1e-3, "fatol": 1e-4, "maxiter": 4000})
            tot += o.fun; th_s[s] = o.x
        return tot, th_s

    mejor = None
    for sh in [0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5, 0.6]:
        tot, th_s = ajustar(sh)
        if mejor is None or tot < mejor[0]:
            mejor = (tot, sh, th_s)
    _, sh, th_s = mejor
    medias, palerta = [], {}
    for s in sitios:
        mu = media_prior(th_s[s])
        post = norm.pdf((g[None, :] - mu[:, None]) / sh) * lik[s]
        post /= post.sum(1, keepdims=True)
        ec = (post * np.exp(g)[None, :]).sum(1)
        pT = post[:, g > np.log(T)].sum(1)
        for y in (1, 2):
            medias.append({"sitio": s, "anio": y, "media_mg_L": float(ec[(anio == y - 1)].mean())})
        for j in range(24):
            palerta[(s, j + 1)] = float(pT[j])
    alertas = [{"sitio": f["sitio"], "mes": int(f["mes"]), "alerta": bool(palerta[(f["sitio"], int(f["mes"]))] > 0.5)}
               for _, f in L.iterrows()]
    return {"alertas": alertas, "medias": medias}


if __name__ == "__main__":
    import sys
    pub = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "publico")
    out = sys.argv[2] if len(sys.argv) > 2 else "referencia.json"
    json.dump(resolver(pub), open(out, "w"), ensure_ascii=False)
