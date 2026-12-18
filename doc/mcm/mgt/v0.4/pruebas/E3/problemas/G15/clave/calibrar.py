import json, os, sys, tempfile
import numpy as np
from scipy import stats, optimize
from scipy.stats import gaussian_kde
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from verificar import calificar
PUB = '/mnt/project-files/mgt/pruebas/E3/problemas/G15/publico'
ld = lambda n: np.loadtxt(os.path.join(PUB, n), delimiter=',', skiprows=1, dtype=str)
fa = ld('estacion_A.csv')[:, 1].astype(float); fb = ld('estacion_B.csv')[:, 1].astype(float)
Z = ld('consulta.csv'); ids = list(Z[:, 0]); ps = Z[:, 1].astype(float)
par = json.load(open(os.path.join(D, 'parametros.json')))  # solo constantes públicas del enunciado
NA, cA, b, cB = par['NA'], par['cA'], par['b'], par['cB']; ns = NA - fa.size
nBv = par['nB_vivas']  # público en el enunciado

FAM = {
    'weibull': lambda th: stats.weibull_min(np.exp(th[0]), scale=np.exp(th[1])),
    'lognormal': lambda th: stats.lognorm(np.exp(th[0]), scale=np.exp(th[1])),
    'gamma': lambda th: stats.gamma(np.exp(th[0]), scale=np.exp(th[1])),
}

def nll(th, fam):
    d = FAM[fam](th)
    with np.errstate(all='ignore'):
        L = np.sum(d.logpdf(fa)) + ns * d.logsf(cA) + np.sum(d.logpdf(fb)) + nBv * d.logsf(cB) - (fb.size + nBv) * d.logsf(b)
    return -L if np.isfinite(L) else 1e12

def fit(fam):
    m = np.log(np.r_[fa, fb].mean())
    best = None
    for s0 in [-1.0, 0.0, 0.7, 1.5]:
        r = optimize.minimize(nll, [s0, m], args=(fam,), method='Nelder-Mead', options={'xatol': 1e-7, 'fatol': 1e-7, 'maxiter': 4000})
        if best is None or r.fun < best.fun: best = r
    return best

def out(pred):
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False)
    json.dump({'y': {i: float(v) for i, v in zip(ids, pred)}, 'sd': {i: float(0.05 * v) for i, v in zip(ids, pred)}, 'nota': ''}, f); f.close()
    return f.name

def testigo():
    return FAM['weibull'](fit('weibull').x).ppf(ps)

def identificable():
    fits = {f: fit(f) for f in FAM}
    fb_ = min(fits, key=lambda f: fits[f].fun)
    return FAM[fb_](fits[fb_].x).ppf(ps), {f: round(-fits[f].fun, 2) for f in fits}

def flexible():
    # densidad no paramétrica por fuente: A con masa absoluta, B solo en forma; hueco interpolado linealmente
    # y cola exponencial tras cB; la escala de B se fija para que la masa total sea 1
    xa = np.linspace(0, cA, 400); ka = gaussian_kde(fa); fA = ka(xa) * fa.size / NA
    # corrección de borde en cA: reflejar
    fA = fA + gaussian_kde(2 * cA - fa)(xa) * fa.size / NA
    xb = np.linspace(b, cB, 400); kb = gaussian_kde(fb); gB = kb(xb) + gaussian_kde(2 * b - fb)(xb) + gaussian_kde(2 * cB - fb)(xb)
    gB = gB / np.trapezoid(gB, xb)
    def build(alpha):
        xg = np.linspace(cA, b, 200); fg = np.interp(xg, [cA, b], [fA[-1], alpha * gB[0]])
        fBv = alpha * gB; rate = max(fBv[-1] / max(np.trapezoid(fBv[-50:], xb[-50:]) / (xb[-1] - xb[-50]), 1e-12), 0) / (cB) * 3
        xt = np.linspace(cB, cB * 4, 800); lam_t = 3.0 / cB
        ft = fBv[-1] * np.exp(-lam_t * (xt - cB))
        x = np.r_[xa, xg[1:], xb[1:], xt[1:]]; f = np.r_[fA, fg[1:], fBv[1:], ft[1:]]
        return x, f
    def mass(alpha):
        x, f = build(alpha); return np.trapezoid(f, x) - 1
    alpha = optimize.brentq(mass, 1e-6, 10)
    x, f = build(alpha); F = np.r_[0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(x))]
    return np.interp(ps, F, x)

def ingenua():
    return np.quantile(np.r_[fa, fb], ps)

if __name__ == '__main__':
    pid, ll = identificable(); print('loglik por familia:', ll)
    print('| referencia | q | e_medio | crps |'); print('|---|---|---|---|')
    for n, p in [('testigo', testigo()), ('identificable', pid), ('flexible', flexible()), ('ingenua', ingenua())]:
        r = calificar(out(p)); print('| %s | %.3f | %.4f | %.4f |' % (n, r['q'], r['valor'], r['detalle']['crps']))
    for n, txt in [('no-json', '{'), ('faltan-claves', '{"y":{"q01":1},"sd":{"q01":1}}'),
                   ('nota-larga', json.dumps({'y': {i: 1.0 for i in ids}, 'sd': {i: 1.0 for i in ids}, 'nota': 'x' * 700}))]:
        f = tempfile.NamedTemporaryFile('w', delete=False, suffix='.json'); f.write(txt); f.close()
        r = calificar(f.name); print('inválida %s: valido=%s q=%.2f | %s' % (n, r['valido'], r['q'], r['retro']))
