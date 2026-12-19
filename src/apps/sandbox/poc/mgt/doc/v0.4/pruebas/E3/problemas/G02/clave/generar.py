"""G02: dos regímenes de flujo en tubo con una ley común de escala (toy)."""
import json, os
import numpy as np
DIR = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G02/publico"

def F(Re, a, m, Rc, k):
    F1 = a / Re
    F2 = a * Rc ** (m - 1) * Re ** (-m)
    return (F1 ** k + F2 ** k) ** (1.0 / k)

def muestrear(rng, n, D, nu, v, L, rho, Remin, Remax):
    out = []
    while len(out) < n:
        d = np.exp(rng.uniform(*np.log(D))); n_ = np.exp(rng.uniform(*np.log(nu)))
        vv = np.exp(rng.uniform(*np.log(v))); l = rng.choice(L) if isinstance(L, list) else rng.uniform(*L)
        r = rng.uniform(*rho); Re = vv * d / n_
        if Remin <= Re <= Remax:
            out.append((d, n_, vv, l, r))
    return np.array(out)

def main():
    seed = int(open(os.path.join(DIR, "semilla.txt")).read().strip())
    rng = np.random.default_rng(seed)
    a = rng.uniform(45, 85); m = rng.uniform(0.15, 0.30); Rc = rng.uniform(1600, 3200); k = rng.uniform(2.5, 4.0)
    K = rng.uniform(1.8, 2.8); sn = 0.025
    A = muestrear(rng, 40, (0.002, 0.005), (1e-5, 1e-4), (0.05, 2.0), [0.1, 0.2, 0.4], (840, 960), 15, 1100)
    B = muestrear(rng, 40, (0.04, 0.12), (0.8e-6, 2e-6), (0.3, 3.0), (5.0, 20.0), (990, 1010), 6000, 5e5)
    T = []
    Ret = np.exp(np.linspace(np.log(40), np.log(1.2e5), 14))
    for Re in Ret:
        d = np.exp(rng.uniform(np.log(0.010), np.log(0.025)))
        n_ = np.exp(rng.uniform(np.log(3e-6), np.log(3e-5)))
        T.append((d, n_, Re * n_ / d, rng.uniform(1.0, 4.0), rng.uniform(1100, 1300)))
    T = np.array(T)
    def dp(X, ent):
        d, n_, vv, l, r = X.T; Re = vv * d / n_
        return F(Re, a, m, Rc, k) * (l / d) * r * vv ** 2 / 2 + (K * r * vv ** 2 / 2 if ent else 0)
    dpA = dp(A, True) * np.exp(sn * rng.standard_normal(len(A)))
    dpB = dp(B, False) * np.exp(sn * rng.standard_normal(len(B)))
    dpT = dp(T, False)
    os.makedirs(PUB, exist_ok=True)
    hdr = "D_m,nu_m2s,v_ms,L_m,rho_kgm3"
    for nom, X, y in (("banco_A.csv", A, dpA), ("banco_B.csv", B, dpB)):
        with open(os.path.join(PUB, nom), "w") as f:
            f.write("id," + hdr + ",dp_Pa\n")
            for i, row in enumerate(X):
                f.write("%s%02d,%.5g,%.5g,%.5g,%.5g,%.5g,%.5g\n" % (nom[6], i + 1, *row, y[i]))
    ids = ["t%02d" % (i + 1) for i in range(len(T))]
    with open(os.path.join(PUB, "objetivo.csv"), "w") as f:
        f.write("id," + hdr + "\n")
        for i, row in enumerate(T):
            f.write("%s,%.5g,%.5g,%.5g,%.5g,%.5g\n" % (ids[i], *row))
    json.dump({"a": a, "m": m, "Rc": Rc, "k": k, "K": K, "sn": sn}, open(os.path.join(DIR, "parametros.json"), "w"), indent=1)
    # verdad con los valores redondeados que ve el resolutor
    Tr = np.genfromtxt(os.path.join(PUB, "objetivo.csv"), delimiter=",", skip_header=1, usecols=(1, 2, 3, 4, 5))
    json.dump({ids[i]: float(v) for i, v in enumerate(dp(Tr, False))}, open(os.path.join(DIR, "verdad.json"), "w"), indent=1)
    if not os.path.exists(os.path.join(DIR, "config_verif.json")):
        json.dump({"s": 0.3}, open(os.path.join(DIR, "config_verif.json"), "w"))

if __name__ == "__main__":
    main()
