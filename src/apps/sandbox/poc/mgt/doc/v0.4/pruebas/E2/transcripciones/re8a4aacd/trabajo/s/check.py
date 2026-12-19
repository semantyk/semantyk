import json,csv,numpy as np
from scipy.spatial import ConvexHull, Delaunay
from scipy import ndimage
D='/tmp/e2/re8a4aacd/'
img=np.array(json.load(open(D+'s/sols.json'))[0])
rd=lambda f:{int(r[0]):int(r[1]) for r in list(csv.reader(open(D+f)))[1:]}
R,C,G=rd('filas.csv'),rd('columnas.csv'),rd('diagonales.csv')
print(all(img[i].sum()==R[i] for i in range(28)),all(img[:,j].sum()==C[j] for j in range(28)),
 all(sum(img[i,i-k] for i in range(28) if 0<=i-k<28)==G[k] for k in range(-27,28)))
lab,n=ndimage.label(img,structure=np.ones((3,3)));print('8-comp',n)
lab4,n4=ndimage.label(img);print('4-comp',n4)
for c in range(1,n+1):
    pts=np.argwhere(lab==c);h=Delaunay(pts)
    allp=np.array([(i,j) for i in range(28) for j in range(28)])
    inside=h.find_simplex(allp,tol=1e-9)>=0
    print(c,len(pts),'hull pts',inside.sum(),'convex',inside.sum()==len(pts))
