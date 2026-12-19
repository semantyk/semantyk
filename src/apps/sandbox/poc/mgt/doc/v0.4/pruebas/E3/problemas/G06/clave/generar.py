#!/usr/bin/env python3
# G06: dos catalogos del mismo campo. B = reflexion + rotacion + escala + traslacion + distorsion radial de A;
# brillo B = zp + m1 + gamma*(m1-m2). Clave: pares verdaderos.
import json, os, numpy as np
K = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G06/publico"

def transformar(x, y, p):
    # distorsion radial (modelo de division) en el marco de A (centro c), luego similitud con reflexion
    dx, dy = x - p["cx"], y - p["cy"]; r2 = (dx*dx + dy*dy)/500.0**2
    fac = 1.0/(1 + p["k"]*r2); xd, yd = p["cx"] + dx*fac, p["cy"] + dy*fac
    yd = -yd  # reflexion
    th = p["th"]; s = p["s"]
    u = s*(np.cos(th)*xd - np.sin(th)*yd) + p["tu"]
    v = s*(np.sin(th)*xd + np.cos(th)*yd) + p["tv"]
    return u, v

def main():
    r = np.random.default_rng(int(open(os.path.join(K, "semilla.txt")).read().strip()))
    N = 2400
    X = r.uniform(-150, 1150, N); Y = r.uniform(-150, 1150, N)
    m1 = 19.5 - r.exponential(1.6, N); col = r.normal(0.6, 0.45, N); m2 = m1 - col
    p = {"cx": 500.0, "cy": 500.0, "k": float(r.uniform(0.20, 0.28)),
         "th": float(r.uniform(np.radians(50), np.radians(310))), "s": float(r.uniform(0.35, 0.6)),
         "tu": float(r.uniform(-300, 300)), "tv": float(r.uniform(-300, 300)),
         "zp": float(r.uniform(-1.5, 1.5)), "gamma": float(r.uniform(0.35, 0.6))}
    # catalogo A: ventana [0,1000]^2, m1 < 18.6
    a1 = m1 + r.normal(0, 0.02, N); a2 = m2 + r.normal(0, 0.02, N)
    inA = (X >= 0) & (X <= 1000) & (Y >= 0) & (Y <= 1000) & (a1 < 18.6)
    # catalogo B: ventana desplazada en el marco de A, limite en su propia banda
    mb = p["zp"] + m1 + p["gamma"]*col; bb = mb + r.normal(0, 0.03, N)
    ox, oy = r.uniform(200, 300), r.uniform(-300, -200)
    inB = (X >= ox) & (X <= ox + 1000) & (Y >= oy + 0) & (Y <= oy + 1000) & (bb < p["zp"] + 18.6 + 0.3)
    u, v = transformar(X, Y, p)
    u = u + r.normal(0, 0.2*p["s"], N); v = v + r.normal(0, 0.2*p["s"], N)
    xa = X + r.normal(0, 0.2, N); ya = Y + r.normal(0, 0.2, N)
    ia = np.where(inA)[0]; ib = np.where(inB)[0]
    ia = ia[r.permutation(len(ia))]; ib = ib[r.permutation(len(ib))]
    idA = {int(k): f"A{j+1:04d}" for j, k in enumerate(ia)}; idB = {int(k): f"B{j+1:04d}" for j, k in enumerate(ib)}
    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, "catalogo_A.csv"), "w") as f:
        f.write("id,x_px,y_px,brillo_1,brillo_2\n")
        for k in sorted(ia, key=lambda k: idA[int(k)]): f.write(f"{idA[int(k)]},{xa[k]:.2f},{ya[k]:.2f},{a1[k]:.3f},{a2[k]:.3f}\n")
    with open(os.path.join(PUB, "catalogo_B.csv"), "w") as f:
        f.write("id,u,v,brillo_B\n")
        for k in sorted(ib, key=lambda k: idB[int(k)]): f.write(f"{idB[int(k)]},{u[k]:.3f},{v[k]:.3f},{bb[k]:.3f}\n")
    pares = sorted((idA[int(k)], idB[int(k)]) for k in set(ia.tolist()) & set(ib.tolist()))
    p.update(ox=float(ox), oy=float(oy), nA=int(len(ia)), nB=int(len(ib)), nPares=len(pares))
    json.dump(p, open(os.path.join(K, "parametros.json"), "w"), indent=1)
    with open(os.path.join(K, "pares_reales.csv"), "w") as f:
        f.write("idA,idB\n")
        for a, b in pares: f.write(f"{a},{b}\n")

if __name__ == "__main__":
    main()
