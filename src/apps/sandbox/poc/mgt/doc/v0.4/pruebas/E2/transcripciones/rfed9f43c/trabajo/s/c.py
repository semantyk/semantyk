import pandas as pd, numpy as np, json
from scipy.optimize import minimize
d=pd.read_csv('/tmp/e2/rfed9f43c/microfonos.csv'); x1=d.x1.values; x2=d.x2.values
N=len(x1)
def regs_fit(regs):
    # param fit of x2 ~ g * x1 delayed by dly (fractional, via FFT on windowed segments)
    def cost(p):
        g,dl=p; c=0
        for s,e in regs:
            seg1=x1[s-64:e+64]; seg2=x2[s-64:e+64]
            n=len(seg1); w=np.fft.rfftfreq(n)*2*np.pi
            y=np.fft.irfft(np.fft.rfft(seg1)*g*np.exp(-1j*w*dl),n)
            c+=np.sum((seg2[64:-64]-y[64:-64])**2)
        return c
    best=None
    for d0 in np.arange(-40,40,0.5):
        r=minimize(cost,[1.0,d0],method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-10})
        if best is None or r.fun<best.fun: best=r
    tot=sum(np.sum(x2[s:e]**2) for s,e in regs)
    return best.x, best.fun/tot
pA,rA=regs_fit([(64,1990)]); print('A',pA,rA)
pB,rB=regs_fit([(10450,11900),(22950,23700)]); print('B',pB,rB)
np.save('/tmp/e2/rfed9f43c/s/p.npy',np.array([pA,pB]))
w=np.fft.rfftfreq(N)*2*np.pi
HA=pA[0]*np.exp(-1j*w*pA[1]); HB=pB[0]*np.exp(-1j*w*pB[1])
X1=np.fft.rfft(x1); X2=np.fft.rfft(x2)
D=HA-HB; print('min|D|',np.abs(D).min())
SA=(X2-HB*X1)/D
sA=np.fft.irfft(SA,N); sB=x1-sA
print('check A-only: corr sA,x1 n<2000', np.corrcoef(sA[100:1900],x1[100:1900])[0,1], np.std(sB[100:1900]))
print('check B-only: std sA', np.std(sA[10500:11800]), np.std(x1[10500:11800]))
print('target std sA,sB',np.std(sA[16000:20000]),np.std(sB[16000:20000]))
np.save('/tmp/e2/rfed9f43c/s/sA.npy',sA)
