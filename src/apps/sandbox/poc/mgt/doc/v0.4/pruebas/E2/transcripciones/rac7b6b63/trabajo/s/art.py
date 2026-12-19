import numpy as np,json
D='/tmp/e2/rac7b6b63/'
def rd(f):
    L=open(D+f).read().split()[1:]; return {int(a):int(b) for a,b in (l.split(',') for l in L)}
R=rd('filas.csv');C=rd('columnas.csv');G=rd('diagonales.csv');N=28
x=np.full((N,N),0.2)
I,J=np.indices((N,N));K=I-J
for it in range(2000):
    for i in range(N): x[i]+= (R[i]-x[i].sum())/N
    x=np.clip(x,0,1)
    for j in range(N): x[:,j]+=(C[j]-x[:,j].sum())/N
    x=np.clip(x,0,1)
    for k in range(-27,28):
        m=K==k; x[m]+=(G[k]-x[m].sum())/m.sum()
    x=np.clip(x,0,1)
thr=np.sort(x.ravel())[-177]
img=(x>=thr).astype(int)
np.save(D+'s/art.npy',img)
print('\n'.join(''.join('#' if v else '.' for v in r) for r in img))
json.dump({"imagen":[''.join(map(str,r)) for r in img],"nota":"Fallback: reconstruccion algebraica (ART) con umbral."},open(D+'resp_art.json','w'))
