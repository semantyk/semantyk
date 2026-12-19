import json, numpy as np, pandas as pd
from scipy import stats
from scipy.special import gammaln
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
def llv(p,ra,c):
    a=1/((1-p)+p*ra); b=ra*a
    return np.log((1-p)*stats.gamma.pdf(v,1/c**2,scale=a*c**2)+p*stats.gamma.pdf(v,1/c**2,scale=b*c**2)).sum()
rows=[]
import sys
for fn in sys.argv[1:]:
  for l in open(fn):
    d=json.loads(l)
    if d['vf']!='gamma' or d['uf']!='gamma': continue
    LU=stats.gamma.logpdf(u,d['k'],scale=1/d['k']).sum()
    LV=llv(d['p'],d['ra'],d['c'])
    LH=-d['chi2']/2
    LL=0
    for (r,yo),(y,pw) in zip([(0.05,0),(0.08,0),(0.11,0),(0.15,2.3172e-07)],d['lo']):
        lam=1e7*pw
        if yo==0: LL+=-lam
        else:
            m=y/pw; n=yo*1e7/m; LL+=n*np.log(lam)-lam-gammaln(n+1)
    rows.append(dict(k=d['k'],p=d['p'],c=d['c'],ra=d['ra'],LU=LU,LV=LV,LH=LH,LL=LL,tot=LU+LV+LH+LL,mid=d['mid'],y15=d['lo'][3][0]))
df=pd.DataFrame(rows).drop_duplicates(['k','p','c'])
df['tot']-=df.tot.max()
pd.set_option('display.width',200)
print(df[['k','p','c','ra','LU','LV','LH','LL','tot','y15']].sort_values('tot',ascending=False).round(3).to_string())
df['tot2']=df.LU+df.LV+df.LH+df.LL/1.7; df['tot2']-=df.tot2.max()
w=np.exp(df.tot2.values); w/=w.sum()
M=np.array(df.mid.tolist())
print(df[['k','p','c','tot2']].assign(w=w).sort_values('w',ascending=False).head(8).round(3).to_string())
for i in np.argsort(-w)[:6]: print(' '.join('%.4g'%x for x in M[i]))
L=np.log(M+0.001)
med=[]
for j in range(M.shape[1]):
    o=np.argsort(L[:,j]); cw=np.cumsum(w[o]); med.append(np.exp(L[o,j][np.searchsorted(cw,0.5)])-0.001)
mean=np.exp((w[:,None]*L).sum(0))-0.001
print('median',' '.join('%.4g'%x for x in med))
print('gmean ',' '.join('%.4g'%x for x in mean))
spread=np.sqrt((w[:,None]*(L-(w[:,None]*L).sum(0))**2).sum(0)); print('sd',np.round(spread,4))
np.save('best.npy',np.array(mean))
