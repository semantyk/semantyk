import json
d='/tmp/e2/r4e19e57f/'
j=json.load(open(d+'resp1.json'))
import pandas as pd
E=pd.read_csv(d+'encuesta_establecimientos.csv').set_index('region').ocupados
for k,D,sD in [('R20',58500,4500),('R24',46500,1500)]:
    Y=E[k]+D; j['y'][k]=float(Y); j['sd'][k]=float(((0.004*Y)**2+sD**2)**.5)
    print(k,Y,j['sd'][k])
json.dump(j,open(d+'resp2.json','w'),ensure_ascii=False)
print(len(j['nota']))
