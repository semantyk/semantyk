import numpy as np, json
b=np.load('best.npy'); Lx=range(30,151,10)
nota=("El desacuerdo es aparente: A sigue y~2.45 L^1.74 y B y~49.1 L; extrapolar A a L>=400 da ~3.5x mas que B, pero no es error de calibracion. Ajuste conjunto (30 puntos, chi2~39) con cruce de regimen 1/y^n=1/(aL^alfa)^n+1/(cL)^n: n=2.01+-0.06, factor de escala libre de B = 0.96+-0.06 (compatible con 1), cruce en L~58. Ambas fuentes valen en regimenes distintos; predigo con ese modelo (incertidumbre ~1%).")
json.dump({"y":{str(L):round(float(v),2) for L,v in zip(Lx,b)},"nota":nota},open('resp.json','w'),ensure_ascii=False)
print(len(nota)); print(open('resp.json').read())
