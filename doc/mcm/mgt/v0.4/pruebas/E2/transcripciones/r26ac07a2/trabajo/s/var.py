exec(open('/tmp/e2/r26ac07a2/s/fit.py').read().split("\nb,t,v,Xa")[0])
for rg in ['R20','R24','R28','R05','R14','R45']:
    row=df.loc[[rg]]
    print(rg,[round(float(row.E.values[0]*np.exp(X(row,k)[0]@fit(k)[0]))) for k in ['','q','i','qi']])
