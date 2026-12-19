import time,sys
sys.argv=['x','0.3','0.5','/dev/null']
src=open('model.py').read().split('r=minimize')[0]
exec(src)
t0=time.time(); 
for _ in range(10): rowll(p0)
print((time.time()-t0)/10)
t0=time.time(); grad(p0); print(time.time()-t0)
