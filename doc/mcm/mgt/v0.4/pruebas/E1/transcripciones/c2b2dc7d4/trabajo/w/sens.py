import subprocess, numpy as np
MID="0.3 0.4 0.5 0.6 0.7 0.8"; HI="0.9 0.95"
base=dict(k=21.18,mlo=0.76390,mhi=2.07184,c1=0.05886,c2=0.06044)
def run(par,R,N='2e7',vf=0):
    p=(1-par['mlo'])/(par['mhi']-par['mlo'])
    out=subprocess.run(['/tmp/e1/c2b2dc7d4/w/run2.sh',N,R,str(par['k']),str(p),str(par['mlo']),str(par['mhi']),str(par['c1']),str(par['c2']),str(vf)],capture_output=True,text=True).stdout
    d={}
    for l in out.split('\n'):
        if l.strip(): a=l.split(); d[float(a[0])]=float(a[1])
    return [d[float(r)] for r in R.split()]
R=MID+" "+HI
b=np.array(run(base,R)); print('base',np.round(b,5))
for key,dl in [('k',2.1),('mlo',0.0036),('mhi',0.019),('c1',0.0033),('c2',0.0066)]:
    par=dict(base); par[key]+=dl
    x=np.array(run(par,R)); print(key,np.round(np.log(x/b)*100,2))
