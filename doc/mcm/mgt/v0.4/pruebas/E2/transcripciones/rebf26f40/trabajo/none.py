exec(open('feats.py').read())
import pickle
rng=np.random.default_rng(2)
lab=np.load('lab.npy'); D=np.load('mix.npz')
def within(pairs): return np.array([int(lab[idx[tuple(e)[0]]]==lab[idx[tuple(e)[1]]]) for e in pairs])
res={}
for mode in ['unif','deg']:
    p=np.ones(N)/N if mode=='unif' else d2/d2.sum()
    dec=set()
    while len(dec)<6000:
        a,b=rng.choice(N,2,p=p)
        if a==b: continue
        e=frozenset((nodes[a],nodes[b]))
        if e in E1 or e in E2 or (A2[a]*A2[b]).sum()<1: continue
        dec.add(e)
    dec=sorted(dec,key=sorted); res[mode]=(F(dec),within(dec))
np.savez('dec.npz',Xu=res['unif'][0],Wu=res['unif'][1],Xd=res['deg'][0],Wd=res['deg'][1])
