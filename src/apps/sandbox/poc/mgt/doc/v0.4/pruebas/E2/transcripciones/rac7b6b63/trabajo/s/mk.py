import numpy as np,json,sys
D='/tmp/e2/rac7b6b63/'
a=np.load(sys.argv[1]);
if a.ndim==3: a=a[0]
json.dump({"imagen":[''.join(map(str,map(int,r))) for r in a],"nota":"SAT (CaDiCaL) con proyecciones exactas en filas, columnas y diagonales, patrones locales 3x3 que prohiben no-convexidad, y cortes perezosos que bloquean componentes invalidas (pequenas, no 4-conexas, no digitalmente convexas)."},open(sys.argv[2],'w'))
