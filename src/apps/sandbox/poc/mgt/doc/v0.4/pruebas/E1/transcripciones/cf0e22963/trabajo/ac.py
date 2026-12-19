import pandas as pd, numpy as np
d=pd.read_csv('post.csv')
d['obs']=d.hasA|d.hasB
d['lc']=np.log(d.Ec)
d['res']=d.lc-d.groupby(['sitio','yr']).lc.transform('mean')
moy=(d.mes-1)%12; d['res']=d.res-d.groupby(moy).res.transform('mean')
for lag in [1,2,3,6,12]:
    a=[];b=[]
    for s,g in d.groupby('sitio'):
        g=g.set_index('mes')
        for m in range(1,25-lag):
            if g.loc[m,'obs'] and g.loc[m+lag,'obs'] and g.loc[m,'Ec']>0.004 and g.loc[m+lag,'Ec']>0.004:
                a.append(g.loc[m,'res']); b.append(g.loc[m+lag,'res'])
    print(lag,len(a),np.corrcoef(a,b)[0,1])
