import pandas as pd, numpy as np, unicodedata, re, sys
from difflib import SequenceMatcher
from scipy.optimize import linear_sum_assignment

a = pd.read_csv('registro_A.csv', dtype=str).fillna('')
b = pd.read_csv('registro_B.csv', dtype=str).fillna('')
MMDD = {'L2', 'L3'}
SWAP = set(sys.argv[1].split(',')) if len(sys.argv) > 1 and sys.argv[1] else set()

def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z ]', ' ', s).split()

def munkey(s):
    t = norm(s)
    return ' '.join(t)

ab = {}
def mun_canon(s):
    t = norm(s)
    return t

a['y'] = a.fecha_nac.str[:4].astype(int); a['m'] = a.fecha_nac.str[5:7].astype(int); a['d'] = a.fecha_nac.str[8:10].astype(int)
p = b.nacimiento.str.split('/', expand=True).astype(int)
b['y'] = p[2]
b['m'] = np.where(b.lote.isin(MMDD), p[0], p[1])
b['d'] = np.where(b.lote.isin(MMDD), p[1], p[0])

def sim(x, y):
    if not x or not y: return None
    return SequenceMatcher(None, x, y).ratio()

def name_sim(na, nb):
    ta, tb = norm(na), norm(nb)
    if not ta or not tb: return 0.0
    best = 0
    # compare first tokens; handle initials
    s = 0; n = 0
    for x in tb:
        if len(x) == 1:
            v = 0.85 if any(t[0] == x for t in ta) else 0.0
        else:
            v = max(SequenceMatcher(None, x, t).ratio() for t in ta)
        s += v; n += 1
    full = SequenceMatcher(None, ' '.join(ta), ' '.join(tb)).ratio()
    return max(s / n, full)

def mun_sim(ma, mb):
    ta, tb = norm(ma), norm(mb)
    fa, fb = ''.join(ta), ''.join(tb)
    if fa == fb: return 1.0
    # abbreviations: initial tokens
    if len(ta) == len(tb) and all((len(y) == 1 and x[0] == y) or (len(x) == 1 and y[0] == x) or x == y for x, y in zip(ta, tb)):
        return 0.95
    return SequenceMatcher(None, fa, fb).ratio()

def date_score(r, s):
    eq = (r.y == s.y) + (r.m == s.m) + (r.d == s.d)
    if eq == 3: return 1.0
    if r.y == s.y and r.m == s.d and r.d == s.m: return 0.7
    if eq == 2:
        # one component off; check digit typo
        return 0.6
    return 0.0 if eq < 2 else 0.6

AY, AM, AD = a.y.values, a.m.values, a.d.values
BY, BM, BD = b.y.values, b.m.values, b.d.values
eq = (AY[:, None] == BY[None, :]).astype(int) + (AM[:, None] == BM[None, :]) + (AD[:, None] == BD[None, :])
swapd = (AY[:, None] == BY[None, :]) & (AM[:, None] == BD[None, :]) & (AD[:, None] == BM[None, :])
# surname blocking key
def sk(s): return s[:2]
apk = np.array([sk(''.join(norm(x))) for x in a.ap_paterno])
bsur = [norm(x) for x in b.apellidos]
cand = set(zip(*np.where((eq >= 2) | swapd)))
# also surname + year within 2
for j, t in enumerate(bsur):
    if not t: continue
    keys = {sk(x) for x in t}
    for i in np.where(np.isin(apk, list(keys)) & (np.abs(AY - BY[j]) <= 1))[0]:
        cand.add((i, j))
print('cands', len(cand), file=sys.stderr)

rows = []
for i, j in cand:
    r = a.iloc[i]; s = b.iloc[j]
    tb = norm(s.apellidos)
    pa, ma = ''.join(norm(r.ap_paterno)), ''.join(norm(r.ap_materno))
    if s.lote in SWAP and len(tb) == 2: tb = tb[::-1]
    sp = sim(pa, tb[0]) if tb else 0
    if len(tb) >= 2:
        sm = sim(ma, ' '.join(tb[1:]).replace(' ', ''))
        sm_s = sm
    else:
        sm = None
    sp_x = sim(pa, tb[1]) if len(tb) >= 2 else 0
    sm_x = sim(ma, tb[0]) if tb else 0
    nsim = name_sim(r.nombre, s.nombre)
    ms = mun_sim(r.municipio, s.municipio)
    e = eq[i, j]
    ds = 1.0 if e == 3 else (0.7 if swapd[i, j] else (0.55 if e == 2 else 0.0))
    if e < 2 and not swapd[i, j]:
        # allow year off by one with same m,d? already counted. Otherwise weak
        ds = 0.0
    smv = sm if sm is not None else 0.75
    score = 3.0 * ds + 2.0 * sp + 1.5 * smv + 2.0 * nsim + 0.6 * ms
    import datetime
    try:
        da=datetime.date(int(r.y),int(r.m),int(r.d)); db=datetime.date(int(s.y),int(s.m),int(s.d)); dd=abs((da-db).days)
    except Exception: dd=99999
    rows.append((i, j, score, ds, sp, smv, nsim, ms, sp_x, sm_x, s.lote, e, dd, len(tb)))
df = pd.DataFrame(rows, columns=['i', 'j', 'score', 'ds', 'sp', 'sm', 'ns', 'ms', 'spx', 'smx', 'lote','e','dd','nt'])
df.to_pickle('cands.pkl')
