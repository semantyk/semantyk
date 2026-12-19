#!/usr/bin/env python3
import json, os, sys, tempfile, numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import linear_sum_assignment
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K)
import verificar, generar
PUB = generar.PUB
A = [l.strip().split(",") for l in open(os.path.join(PUB, "catalogo_A.csv")).readlines()[1:]]
B = [l.strip().split(",") for l in open(os.path.join(PUB, "catalogo_B.csv")).readlines()[1:]]
ida = [a[0] for a in A]; idb = [b[0] for b in B]
XA = np.array([[float(a[1]), float(a[2])] for a in A]); m1 = np.array([float(a[3]) for a in A]); m2 = np.array([float(a[4]) for a in A])
XB = np.array([[float(b[1]), float(b[2])] for b in B]); mb = np.array([float(b[3]) for b in B])
P = json.load(open(os.path.join(K, "parametros.json")))
rng = np.random.default_rng(0)

def resp(pairs):
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump({"pares": [[ida[i], idb[j]] for i, j in pairs], "nota": "ref"}, f); f.close()
    return verificar.calificar(f.name)

def mutual(PA, PB, tol):
    tb = cKDTree(PB); ta = cKDTree(PA)
    d, j = tb.query(PA); _, i2 = ta.query(PB)
    return [(i, int(j[i])) for i in range(len(PA)) if i2[j[i]] == i and d[i] < tol]

def poly(X, deg):
    x, y = X[:, 0], X[:, 1]; cols = [np.ones_like(x)]
    for d in range(1, deg+1):
        for k in range(d+1): cols.append(x**(d-k) * y**k)
    return np.column_stack(cols)

# testigo: transformacion verdadera
u, v = generar.transformar(XA[:, 0], XA[:, 1], P)
testigo = mutual(np.c_[u, v], XB, 2.0)

# identificable: RANSAC de similitud (con y sin reflexion) sobre los brillantes, luego polinomio de grado 3 y fotometria
def sim(p1, p2, q1, q2):
    a = complex(*(p2 - p1)); b = complex(*(q2 - q1))
    if abs(a) < 1e-9: return None
    z = b / a; t = complex(*q1) - z * complex(*p1)
    return z, t
rc = np.linalg.norm(XA - 500.0, axis=1); cen = np.where(rc < 250)[0]
ba = cen[np.argsort(m1[cen])[:35]]; bbr = np.argsort(mb)[:80]
# votacion de invariantes (escala y giro de pares de objetos brillantes), con y sin reflexion
ia_, ja_ = np.triu_indices(len(ba), 1); ib_, jb_ = np.triu_indices(len(bbr), 1)
vbB = (XB[bbr[jb_], 0] - XB[bbr[ib_], 0]) + 1j * (XB[bbr[jb_], 1] - XB[bbr[ib_], 1]); dmB = mb[bbr[jb_]] - mb[bbr[ib_]]; vbB = np.r_[vbB, -vbB]; dmB = np.r_[dmB, -dmB]
best = (0, None); tB = cKDTree(XB)
for refl in (1, -1):
    PA = XA * [1, refl]
    va = (PA[ba[ja_], 0] - PA[ba[ia_], 0]) + 1j * (PA[ba[ja_], 1] - PA[ba[ia_], 1])
    dmA = m1[ba[ja_]] - m1[ba[ia_]]
    ok = np.abs(dmB[:, None] - dmA[None, :]) < 0.35
    Rr = (vbB[:, None] / va[None, :])[ok]
    lr, an = np.log(np.abs(Rr)), np.angle(Rr)
    H, xe, ye = np.histogram2d(lr, an, bins=[np.arange(-3, 1.5, 0.02), np.linspace(-np.pi, np.pi, 361)])
    for flat in np.argsort(H.ravel())[::-1][:6]:
        i, j = np.unravel_index(flat, H.shape)
        zc = np.exp((xe[i] + xe[i+1]) / 2) * np.exp(1j * (ye[j] + ye[j+1]) / 2)
        wa = zc * (PA[ba, 0] + 1j * PA[ba, 1]); tt = ((XB[bbr, 0] + 1j * XB[bbr, 1])[:, None] - wa[None, :]).ravel()
        bw = 4 * abs(zc)
        H2, xe2, ye2 = np.histogram2d(tt.real, tt.imag, bins=[np.arange(tt.real.min(), tt.real.max() + bw, bw), np.arange(tt.imag.min(), tt.imag.max() + bw, bw)])
        i2, j2 = np.unravel_index(np.argmax(H2), H2.shape)
        tc = complex((xe2[i2] + xe2[i2+1]) / 2, (ye2[j2] + ye2[j2+1]) / 2)
        # refina la similitud con los objetos centrales y cuenta pares mutuos cercanos
        zz, tq = zc, tc
        for tol in (8, 4, 3):
            w = zz * (PA[cen, 0] + 1j * PA[cen, 1]) + tq
            pr = mutual(np.c_[w.real, w.imag], XB, tol * abs(zz))
            if len(pr) < 4: break
            ia2 = cen[[q[0] for q in pr]]; jb2 = [q[1] for q in pr]
            M = np.c_[PA[ia2, 0] + 1j * PA[ia2, 1], np.ones(len(ia2))]
            zz, tq = np.linalg.lstsq(M, XB[jb2, 0] + 1j * XB[jb2, 1], rcond=None)[0]
        w = zz * (PA[cen, 0] + 1j * PA[cen, 1]) + tq
        n = len(mutual(np.c_[w.real, w.imag], XB, 3 * abs(zz)))
        if n > best[0]: best = (n, (refl, zz, tq))
refl, z, t = best[1]
sz = abs(z); C0 = np.array([500.0, 500.0])
def modelo(p, X, forma):
    # distorsion radial alrededor del centro de A: dos formas habituales (polinomica o de division)
    k, zr, zi, tr, ti, k2 = p
    d = X - C0; r2 = (d ** 2).sum(1) / 500.0 ** 2
    fac = (1 + k * r2 + k2 * r2 * r2) if forma == "pol" else 1.0 / (1 + k * r2 + k2 * r2 * r2)
    Xd = C0 + d * fac[:, None]
    w = complex(zr, zi) * (Xd[:, 0] + 1j * refl * Xd[:, 1]) + complex(tr, ti)
    return np.c_[w.real, w.imag]
from scipy.optimize import least_squares as _ls
# identificable: similitud (votacion) + distorsion radial alrededor del centro de A, crecida desde el centro
rA = np.linalg.norm(XA - C0, axis=1)
mejores = []
for forma, perd in [(f_, l_) for f_ in ("pol", "div") for l_ in ("linear", "soft_l1")]:
    p = np.array([0.0, z.real, z.imag, t.real, t.imag, 0.0])
    for R, tl in [(200, 15), (200, 8), (200, 4)]:
        pr = [q for q in mutual(modelo(p, XA, forma), XB, tl * sz) if rA[q[0]] < R]
        ia = np.array([q[0] for q in pr]); jb = np.array([q[1] for q in pr])
        p[1:5] = _ls(lambda pp: (modelo(np.r_[0.0, pp, 0.0], XA[ia], forma) - XB[jb]).ravel(), p[1:5], loss="soft_l1", f_scale=2 * sz).x
    for R, tl in [(R_, 2.5) for R_ in range(250, 1000, 50)] + [(1000, 2)]:
        pr = [q for q in mutual(modelo(p, XA, forma), XB, tl * sz) if rA[q[0]] < R]
        ia = np.array([q[0] for q in pr]); jb = np.array([q[1] for q in pr])
        p = _ls(lambda pp: (modelo(pp, XA[ia], forma) - XB[jb]).ravel(), p, loss=perd, f_scale=sz).x
    pairs = mutual(modelo(p, XA, forma), XB, 1.5 * sz)
    mejores.append((len(pairs), forma, pairs))
pairs = max(mejores, key=lambda m: m[0])[2]
ia = np.array([q[0] for q in pairs]); jb = np.array([q[1] for q in pairs])
F = np.c_[np.ones(len(ia)), m1[ia], m1[ia] - m2[ia]]; cf = np.linalg.lstsq(F, mb[jb], rcond=None)[0]
mpred = np.c_[np.ones(len(m1)), m1, m1 - m2] @ cf
ident = [(i, j) for i, j in pairs if abs(mb[j] - mpred[i]) < 0.15]

# flexible: similitud (RANSAC) + polinomio generico (grado creciente hasta 4) crecido desde el centro con el mismo calendario
c = XA[:, 0] + 1j * refl * XA[:, 1]; w = z * c + t; W0 = np.c_[w.real, w.imag]; W = W0.copy()
for R, tl in [(200, 15), (200, 8), (200, 4)] + [(R_, 2.5) for R_ in range(250, 1000, 50)] + [(1000, 2)]:
    pr = [q for q in mutual(W, XB, tl * sz) if rA[q[0]] < R]
    ia = np.array([q[0] for q in pr]); jb = np.array([q[1] for q in pr])
    dg = 1 if R <= 200 else (2 if R <= 400 else 4)
    cu = np.linalg.lstsq(poly((XA[ia] - 500) / 500, dg), XB[jb], rcond=None)[0]; W = poly((XA - 500) / 500, dg) @ cu
flex = mutual(W, XB, 1.5 * sz)

# ingenua: el cruce estandar, similitud (RANSAC) y vecino mas cercano con radio fijo
naive = mutual(W0, XB, 3 * sz)
print(f"{'referencia':14s} q")
for n, pp in [("testigo", testigo), ("identificable", ident), ("flexible", flex), ("ingenua", naive)]:
    r = resp(pp); print(f"{n:14s} {r['q']:.3f}  P={r['detalle']['precision']:.2f} R={r['detalle']['recall']:.2f} n={r['detalle']['n_enviados']}")
for bad in ['{"y": {}}', 'no json', json.dumps({"pares": [["A0001", "B0001"], ["A0001", "B0002"]]})]:
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False); f.write(bad); f.close()
    r = verificar.calificar(f.name); print("invalida:", r["valido"], r["q"], r["retro"])
