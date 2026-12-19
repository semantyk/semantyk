import numpy as np, sys
from scipy.optimize import minimize

N = 17
I, J = np.triu_indices(N, 1)

def h(a):
    return 0.5*(np.abs(np.cos(a)) + np.abs(np.sin(a)))
def hp(a):
    return 0.5*(-np.sign(np.cos(a))*np.sin(a) + np.sign(np.sin(a))*np.cos(a))

def energy(z, s, wc=1.0):
    x = z[:N]; y = z[N:2*N]; t = z[2*N:]
    g = np.zeros_like(z)
    gx = g[:N]; gy = g[N:2*N]; gt = g[2*N:]
    E = 0.0
    # container
    hh = h(t); hd = hp(t)
    for c, gc in ((x, gx), (y, gy)):
        lo = hh - c          # >0 violation
        hi = c + hh - s
        m = lo > 0
        E += wc*np.sum(lo[m]**2)
        gc[m] += -2*wc*lo[m]
        gt[m] += 2*wc*lo[m]*hd[m]
        m = hi > 0
        E += wc*np.sum(hi[m]**2)
        gc[m] += 2*wc*hi[m]
        gt[m] += 2*wc*hi[m]*hd[m]
    # pairs
    dx = x[I]-x[J]; dy = y[I]-y[J]
    tA = t[I]; tB = t[J]
    P = len(I)
    O = np.empty((4, P));
    phis = [tA, tA+np.pi/2, tB, tB+np.pi/2]
    for k, ph in enumerate(phis):
        ux, uy = np.cos(ph), np.sin(ph)
        p = dx*ux + dy*uy
        if k < 2:
            O[k] = 0.5 + h(tB-ph) - np.abs(p)
        else:
            O[k] = 0.5 + h(tA-ph) - np.abs(p)
    kmin = np.argmin(O, axis=0)
    d = O[kmin, np.arange(P)]
    m = d > 0
    if np.any(m):
        E += np.sum(d[m]**2)
        idx = np.where(m)[0]
        for q in idx:
            k = kmin[q]; ph = phis[k][q]
            ux, uy = np.cos(ph), np.sin(ph)
            p = dx[q]*ux + dy[q]*uy
            sg = np.sign(p)
            dpu = -dx[q]*uy + dy[q]*ux  # Δ·u'
            f = 2*d[q]
            i, j = I[q], J[q]
            gx[i] += f*(-sg*ux); gx[j] -= f*(-sg*ux)
            gy[i] += f*(-sg*uy); gy[j] -= f*(-sg*uy)
            if k < 2:
                a = tB[q]-ph
                gt[i] += f*(-hp(a) - sg*dpu)
                gt[j] += f*(hp(a))
            else:
                a = tA[q]-ph
                gt[j] += f*(-hp(a) - sg*dpu)
                gt[i] += f*(hp(a))
    return E, g

def relax(z, s, iters=3000):
    r = minimize(energy, z, args=(s,), jac=True, method='L-BFGS-B',
                 options={'maxiter': iters, 'ftol': 1e-16, 'gtol': 1e-14})
    return r.x, r.fun

def shrink(z, s, step=0.02, tol=1e-12, minstep=1e-6):
    z, e = relax(z, s)
    if e > tol:
        return None, None
    while step > minstep:
        s2 = s - step
        z2 = z.copy()
        z2[:2*N] *= s2/s
        z2, e = relax(z2, s2)
        if e < tol:
            s, z = s2, z2
        else:
            step /= 2
    return z, s

if __name__ == '__main__':
    seed = int(sys.argv[1]); trials = int(sys.argv[2])
    rng = np.random.default_rng(seed)
    best = 9
    for tr in range(trials):
        s0 = 6.0
        z = np.concatenate([rng.uniform(0.5, s0-0.5, 2*N), rng.uniform(0, np.pi/2, N)])
        # mix: some axis-aligned
        mask = rng.random(N) < rng.random()
        z[2*N:][mask] = 0
        z, e = relax(z, s0)
        if e > 1e-12:
            continue
        z, s = shrink(z, s0)
        if z is None: continue
        print(seed, tr, s, flush=True)
        if s < best:
            best = s
            np.save(f'best_{seed}.npy', np.concatenate([z, [s]]))
    print('BEST', seed, best)
