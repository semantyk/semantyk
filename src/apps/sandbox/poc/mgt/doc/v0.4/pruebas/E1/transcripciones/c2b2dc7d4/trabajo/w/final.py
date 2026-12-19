from core import *
import json,sys,multiprocessing as mp
VF=sys.argv[1]; out=sys.argv[2]
t=json.load(open('state_%s.json'%VF))['t0']
def job(r): return ywait(tuple(t),r,vfam=VF,h=0.002)
if __name__=='__main__':
    y=mp.Pool(4).map(job,ZONA)
    with open(out,'w') as f:
        f.write('rho,y\n')
        for r,yy in zip(ZONA,y): f.write('%g,%.6g\n'%(r,yy))
    print(t); print(open(out).read())
