import numpy as np, json
from scipy.signal import welch
sA=np.load('/tmp/e2/rfed9f43c/s/sA.npy'); N=len(sA)
noise=np.r_[sA[10500:11850],sA[23000:23650]]
f,Pn=welch(noise,nperseg=128)
f,Ps=welch(sA[15000:21000],nperseg=128)
G=np.clip((Ps-Pn)/Ps,0,1)
ff=np.fft.rfftfreq(N)
Gi=np.interp(ff,f,G)
y=np.fft.irfft(np.fft.rfft(sA)*Gi,N)
yn=np.fft.irfft(np.fft.rfft(np.r_[noise,np.zeros(N-len(noise))])*Gi,N)[:len(noise)]
print('corr raw vs wiener',np.corrcoef(y[16000:20000],sA[16000:20000])[0,1],'noise std after',np.std(yn[50:-50]),'before',np.std(noise))
sd=float(max(np.std(yn[50:-50]),0.01))*1.3
ks=[str(n) for n in range(16000,20000)]
out={'y':{k:float(y[int(k)]) for k in ks},'sd':{k:sd for k in ks},
'nota':'Modelo de retardo fraccional+ganancia. Estimé x2=gA*x1(n-dA) en n<2000 (solo A: g=0.841,d=1.549) y en tramos solo-B detectados por ajuste FIR en ventanas (10450-11900, 22950-23700: g=1.428,d=18.40). Separación por frecuencia: SA1=(X2-HB X1)/(HA-HB) (min|HA-HB|=0.59), luego filtro de Wiener suave con PSD de ruido medida en tramos solo-B. sd = ruido residual estimado.'}
json.dump(out,open('/tmp/e2/rfed9f43c/resp.json','w'))
print('sd',sd)
