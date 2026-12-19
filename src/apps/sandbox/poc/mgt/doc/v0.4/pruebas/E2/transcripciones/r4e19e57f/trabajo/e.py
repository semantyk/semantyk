exec(open('/tmp/e2/r4e19e57f/c.py').read().split("for form in")[0])
zx=pd.read_csv(d+'zona_x.csv').id.tolist()
for form in [['1','f','i'],['1','f','li'],['1','f','i','i2'],['1','f','i','f2']]:
    b,res,A,y,s=fit(form,True)
    pr=[]
    for k in ['R20','R24','R28','R21','R15','R05','R14','R08']:
        a=np.append(cols(r.loc[[k]],form)[0],0); pr.append(round(r.loc[k,'E']*np.exp(a@b)))
    print(form,pr)
