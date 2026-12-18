import numpy as np, pandas as pd, json
K="/home/user/.e2k/problemas/E22/clave/"
P="/mnt/project-files/mgt/pruebas/E2/problemas/E22/publico/"
d=pd.read_csv(P+"microfonos.csv"); x1=d.x1.values; x2=d.x2.values; NT=len(x1)
par=json.load(open(K+"parametros.json")); I0,I1=par["intervalo"]
tgt=pd.read_csv(K+"objetivo.csv").a1.values
def rho(y): return np.corrcoef(y[I0:I1],tgt)[0,1]
def unmix(HA1,HA2,HB1,HB2,n):
  X1=np.fft.rfft(x1,n);X2=np.fft.rfft(x2,n)
  den=HA1*HB2-HB1*HA2
  Y=HA1*(HB2*X1-HB1*X2)/den
  return np.fft.irfft(Y,n)[:NT]
n=1<<16; w=2*np.pi*np.fft.rfftfreq(n)
H=lambda g,dd: g*np.exp(-1j*w*dd)
gA,gB,dA,dB=par["gA"],par["gB"],par["dA"],par["dB"]
yt=unmix(H(gA[0],dA[0]),H(gA[1],dA[1]),H(gB[0],dB[0]),H(gB[1],dB[1]),n)
print("testigo rho",rho(yt))
print("naive mic1",rho(x1), "mic2",rho(x2))
# identifiable: relative transfer from A-only segment
def rel_fit(a,b,seg):
  # fit b ≈ r * a(t - tau): LS on cross-spectrum; grid search tau then gain
  aa=a[seg];bb=b[seg]; m=len(aa); nn=1<<int(np.ceil(np.log2(2*m)))
  Aa=np.fft.rfft(aa*np.hanning(m),nn);Bb=np.fft.rfft(bb*np.hanning(m),nn); ww=2*np.pi*np.fft.rfftfreq(nn)
  best=None
  for tau in np.arange(-30,30,0.02):
    Hh=np.exp(-1j*ww*tau)
    r=np.real(np.vdot(Hh*Aa,Bb))/np.real(np.vdot(Aa,Aa))
    res=np.sum(np.abs(Bb-r*Hh*Aa)**2)/np.sum(np.abs(Bb)**2)
    if best is None or res<best[2]: best=(r,tau,res)
  return best
rA=rel_fit(x1,x2,slice(100,1900)); print("A rel",rA, gA[1]/gA[0], dA[1]-dA[0])
# scan windows
W=800
fits=[]
for s0 in range(2000,NT-W,400):
  fits.append((s0,)+rel_fit(x1,x2,slice(s0,s0+W)))
for f in fits[:]:
  if f[3]<0.01: print(f)
print("B rel true",gB[1]/gB[0], dB[1]-dB[0])
