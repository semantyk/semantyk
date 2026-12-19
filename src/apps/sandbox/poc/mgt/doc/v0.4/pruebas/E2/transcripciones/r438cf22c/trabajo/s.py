import pandas as pd, numpy as np, sys
from scipy.optimize import linear_sum_assignment
a = pd.read_csv('registro_A.csv', dtype=str).fillna(''); b = pd.read_csv('registro_B.csv', dtype=str).fillna('')
d = pd.read_pickle('cands.pkl')
TH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
out = sys.argv[2] if len(sys.argv) > 2 else None

a['y']=a.fecha_nac.str[:4].astype(int); a['m']=a.fecha_nac.str[5:7].astype(int); a['d']=a.fecha_nac.str[8:10].astype(int)
p=b.nacimiento.str.split('/',expand=True).astype(int); b['y']=p[2]
b['m']=np.where(b.lote.isin(['L2','L3']),p[0],p[1]); b['d']=np.where(b.lote.isin(['L2','L3']),p[1],p[0])
d['dy']=abs(a.y.values[d.i]-b.y.values[d.j]); d['dm']=abs(a.m.values[d.i]-b.m.values[d.j]); d['dday']=abs(a.d.values[d.i]-b.d.values[d.j])
def dsc(r):
    if r.e == 3: return 3.0
    if r.ds == 0.7: return 2.0
    near = (r.dy<=1)+(r.dm<=1)+(r.dday<=1)
    if r.e == 2 and near==3: return 2.0
    if r.e == 2: return 0.8
    if r.e == 1 and near==3: return 1.2
    if near==3: return 0.6
    return -3.0
def _old(r):
    if r.e == 3: return 3.0
    if r.ds == 0.7: return 2.0
    if r.e == 2 and r.dd <= 31: return 2.0      # one comp off, close
    if r.dd <= 400 and r.e >= 1: return 1.2      # shifted year/day
    if r.e == 2: return 0.6                      # single component wildly off (typo in year/month)
    if r.dd <= 400: return 0.5
    return -3.0

def sur(r):
    sp = r.sp; sm = r.sm
    x = 0
    x += 3.0 * (sp - 0.75) / 0.25
    if r.nt >= 2: x += 2.0 * (sm - 0.75) / 0.25
    return x

def nm(r):
    return 3.0 * (r.ns - 0.7) / 0.3

d['dsc'] = d.apply(dsc, axis=1)
d['sur'] = d.apply(sur, axis=1)
d['nm'] = d.apply(nm, axis=1)
d['mu'] = 1.0 * (d.ms - 0.8) / 0.2
d['tot'] = d.dsc + d.sur + d.nm + d.mu
d = d[d.tot > -5]
ii = sorted(set(d.i)); jj = sorted(set(d.j)); ix = {v: k for k, v in enumerate(ii)}; jx = {v: k for k, v in enumerate(jj)}
M = np.full((len(ii), len(jj)), -1000.0)
for r in d.itertuples(): M[ix[r.i], jx[r.j]] = r.tot
R, C = linear_sum_assignment(-M)
sel = pd.DataFrame([(ii[r], jj[c]) for r, c in zip(R, C) if M[r, c] > -1000], columns=['i', 'j']).merge(d, on=['i', 'j'])
print('assigned', len(sel))
for t in [-2, 0, 1, 2, 3, 4, 5, 6]:
    print(t, (sel.tot > t).sum())
if out:
    s = sel[sel.tot > TH]
    pd.DataFrame({'id_a': a.id_a.values[s.i], 'id_b': b.id_b.values[s.j]}).to_csv(out, index=False)
    print('wrote', len(s))
if len(sys.argv) > 3:
    lo, hi = map(float, sys.argv[3].split(':'))
    g = sel[(sel.tot > lo) & (sel.tot < hi)].sort_values('tot')
    for r in g.itertuples():
        A = a.iloc[r.i]; B = b.iloc[r.j]
        print(round(r.tot, 1), r.e, r.dd, round(r.sp, 2), round(r.sm, 2), round(r.ns, 2), round(r.ms, 2), '|', A.nombre, '/', A.ap_paterno, A.ap_materno, A.fecha_nac, A.municipio, '||', B.lote, B.nombre, '/', B.apellidos, B.nacimiento, B.municipio)
