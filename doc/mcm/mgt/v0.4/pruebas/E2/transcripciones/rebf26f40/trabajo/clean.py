exec(open('feats.py').read())
import pickle
P=pickle.load(open('pairs.pkl','rb')); r=np.load('r_v2o_b.npy')
Ac=A1.copy()
for e,ri in zip(P['v2o'],r):
    u,v=[idx[x] for x in e]
    if ri>0.5: Ac[u,v]=Ac[v,u]=1
def cnc(pairs,soft=False):
    out=[]
    for e in pairs:
        u,v=[idx[x] for x in e]
        a=Ac[u].copy(); b=Ac[v].copy(); a[v]=0;b[u]=0
        out.append((a*b).sum())
    return np.array(out)
# LOO for v2o pairs that are in Ac: the pair itself is excluded by a[v]=0 so fine
np.savez('cnc.npz',r=cnc(P['ref']),o=cnc(P['v2o']),f=cnc(P['fal']))
