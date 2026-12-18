import numpy as np,json
P=np.array([
[771,1187,1635,2104,2586,3076,3571,4069,4569,5071,5573,6075,6578],
[797,1244,1726,2228,2738,3251,3764,4276,4785,5292,5797,6300,6802],
[814,1286,1798,2327,2859,3388,3910,4426,4937,5442,5944,6442,6938],
[784,1219,1693,2190,2702,3220,3742,4264,4784,5303,5818,6331,6841],
[793,1242,1734,2253,2786,3325,3864,4399,4929,5452,5969,6480,6985]],float)
g=np.exp(np.log(P).mean(0));print(np.round(g),np.round((P.max(0)-P.min(0))/g*100,1))
Z=range(30,151,10)
nota=("Las fuentes no se contradicen: miden regimenes distintos. A sigue y~2.55 L^1.70 (L pequenos) y B y~49 L^1.0 (L grandes); ambas leyes se cruzan cerca de L~60, justo en la zona x, asi que extrapolar cualquiera sola falla (A daria hasta 2x). Ajuste conjunto A+B a curvas de cruce suaves (y=aL^a/(1+(L/Lc)^(n(a-b)))^(1/n) con n=2-4, tanh, erf); la ligera curvatura de A confirma Lc~55-62. Supuse B sin sesgo de calibracion (no identificable sin traslape). Prediccion = media geometrica del ensamble; dispersion ~5%.")
print(len(nota))
json.dump({"y":{str(L):float(round(v,1)) for L,v in zip(Z,g)},"nota":nota},open('/tmp/e1/cd9e61f3b/resp.json','w'),ensure_ascii=False)
