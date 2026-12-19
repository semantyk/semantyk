import numpy as np, sys
from scipy.optimize import minimize
N = 17
I, J = np.triu_indices(N, 1)
P = len(I); AR = np.arange(P)
def h(a): return 0.5*(np.abs(np.cos(a)) + np.abs(np.sin(a)))
def hp(a): return 0.5*(-np.sign(np.cos(a))*np.sin(a) + np.sign(np.sin(a))*np.cos(a))

def energy(z, s):
    x = z[:N]; y = z[N:2*N]; t = z[2*N:]
    gx = np.zeros(N); gy = np.zeros(N); gt = np.zeros(N); gs = 0.0
    E = 0.0
    hh = h(t); hd = hp(t)
    for c, gc in ((x, gx), (y, gy)):
        lo = np.maximum(hh - c, 0); hi = np.maximum(c + hh - s, 0)
        E += np.sum(lo**2) + np.sum(hi**2)
        gc += -2*lo + 2*hi
        gt += 2*(lo+hi)*hd
        gs += -2*np.sum(hi)
    dx = x[I]-x[J]; dy = y[I]-y[J]; tA = t[I]; tB = t[J]
    PH = np.stack([tA, tA+np.pi/2, tB, tB+np.pi/2])
    UX = np.cos(PH); UY = np.sin(PH)
    Pp = dx*UX + dy*UY
    OTH = np.stack([tB, tB, tA, tA])
    O = 0.5 + h(OTH-PH) - np.abs(Pp)
    k = np.argmin(O, axis=0)
    d = O[k, AR]
    m = d > 0
    if m.any():
        q = AR[m]; kk = k[m]; dd = d[m]
        E += np.sum(dd**2)
        ux = UX[kk, q]; uy = UY[kk, q]; sg = np.sign(Pp[kk, q])
        ddx = dx[q]; ddy = dy[q]
        dpu = -ddx*uy + ddy*ux
        a = OTH[kk, q] - PH[kk, q]
        f = 2*dd
        i = I[q]; j = J[q]
        np.add.at(gx, i, -f*sg*ux); np.add.at(gx, j, f*sg*ux)
        np.add.at(gy, i, -f*sg*uy); np.add.at(gy, j, f*sg*uy)
        own = np.where(kk < 2, i, j); oth = np.where(kk < 2, j, i)
        np.add.at(gt, own, f*(-hp(a) - sg*dpu))
        np.add.at(gt, oth, f*hp(a))
    return E, np.concatenate([gx, gy, gt]), gs

def relax(z, s, iters=5000):
    f = lambda zz: energy(zz, s)[:2]
    r = minimize(f, z, jac=True, method='L-BFGS-B', options={'maxiter': iters, 'ftol': 1e-18, 'gtol': 1e-15})
    return r.x, r.fun

def soft(z, s, mu):
    def f(w):
        E, g, gs = energy(w[:-1], w[-1])
        return w[-1] + mu*E, np.concatenate([mu*g, [1 + mu*gs]])
    r = minimize(f, np.concatenate([z, [s]]), jac=True, method='L-BFGS-B', options={'maxiter': 5000, 'ftol': 1e-18, 'gtol': 1e-13})
    return r.x[:-1], r.x[-1]

def run_soft(z, s, mus=(10, 30, 100, 300, 1e3, 3e3, 1e4, 1e5, 1e6, 1e7, 1e8)):
    for mu in mus:
        z, s = soft(z, s, mu)
    return z, s

def shrink(z, s, step=0.01, tol=1e-14, minstep=1e-7):
    z, e = relax(z, s)
    while e > tol:
        s += 1e-6; z, e = relax(z, s)
    while step > minstep:
        s2 = s - step
        z2 = z.copy(); z2[:2*N] *= s2/s
        z2, e = relax(z2, s2)
        if e < tol: s, z = s2, z2
        else: step /= 2
    return z, s

if __name__ == '__main__':
    seed = int(sys.argv[1]); trials = int(sys.argv[2])
    rng = np.random.default_rng(seed)
    best = 9
    import time
    for tr in range(trials):
        s0 = 6.0
        z = np.concatenate([rng.uniform(0.5, s0-0.5, 2*N), rng.uniform(0, np.pi/2, N)])
        mask = rng.random(N) < rng.random()
        z[2*N:][mask] = 0
        z, s = run_soft(z, s0)
        z, s = shrink(z, s+1e-5)
        print(seed, tr, round(s, 6), flush=True)
        if s < best:
            best = s
            np.save(f'b2_{seed}.npy', np.concatenate([z, [s]]))
    print('BEST', seed, best)
