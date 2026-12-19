import sys; sys.path.insert(0,'/tmp/e2/rb924c2ea/s')
from rcp import *
# baseline
base=sgs(topo_from_prio(list(range(n)),pred,succ),pred,succ); print('base',ms(base))
# critical path LB
es=[0]*n
order=topo_from_prio(list(range(n)),pred,succ)
for j in order: es[j]=max([es[i]+dur[i] for i in pred[j]],default=0)
print('CP LB',max(es[j]+dur[j] for j in range(n)))
print('res LB',[sum(dur[j]*req[j][k] for j in range(n))/cap[k] for k in range(4)])
# LFT
lf=[0]*n; CP=max(es[j]+dur[j] for j in range(n))
for j in reversed(order): lf[j]=min([lf[k]-dur[k] for k in succ[j]],default=CP)
st=sgs(topo_from_prio(lf,pred,succ),pred,succ); print('LFT',ms(st))
st2=fbi(st); print('LFT+FBI',ms(st2))
