exec(open('/tmp/e2/r30a11d7b/w/d.py').read().split("lp=np.mean")[0])
for k,i in enumerate(z):
    if i in ('R20','R24','R05','R14'): print(i,[round(float(np.exp(p[0][k])*df.e[i])) for p in preds])
