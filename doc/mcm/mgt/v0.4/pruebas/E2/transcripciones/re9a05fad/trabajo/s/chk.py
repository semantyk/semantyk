import json,csv
import numpy as np
from scipy import ndimage
D='/tmp/e2/re9a05fad/'
img=np.array([[int(c) for c in r] for r in json.load(open(D+'s/sols.json'))[0]])
R=[int(b) for a,b in list(csv.reader(open(D+'filas.csv')))[1:]]
C=[int(b) for a,b in list(csv.reader(open(D+'columnas.csv')))[1:]]
G={int(a):int(b) for a,b in list(csv.reader(open(D+'diagonales.csv')))[1:]}
print((img.sum(1)==R).all(),(img.sum(0)==C).all(),all(sum(img[i,j] for i in range(28) for j in range(28) if i-j==k)==v for k,v in G.items()))
l4,n4=ndimage.label(img);l8,n8=ndimage.label(img,structure=np.ones((3,3)))
print(n4,n8,np.bincount(l4.ravel())[1:])
json.dump({"imagen":[''.join(map(str,r)) for r in img],"nota":"SAT (pysat/CaDiCaL): 4 objetos etiquetados, proyecciones exactas por cardinalidad, no contacto 8-vecinos, contigüidad de cada objeto a lo largo de rectas en 16 direcciones racionales (necesaria para convexidad digital), tamaño>=12. Enumeración con cláusulas de bloqueo: solución única."},open(D+'respuesta.json','w'))
