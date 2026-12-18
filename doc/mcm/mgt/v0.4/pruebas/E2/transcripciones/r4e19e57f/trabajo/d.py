exec(open('/tmp/e2/r4e19e57f/c.py').read().split("for form in")[0])
import json
form=['1','f','i']
# find extra so chi2/dof=1
lo,hi=0,0.3
for _ in range(50):
    m=(lo+hi)/2; b,res,A,y,s=fit(form,True,extra=m)
    if (res**2).sum()/(len(y)-A.shape[1])>1: lo=m
    else: hi=m
extra=m; b,res,A,y,s=fit(form,True,extra=extra)
W=1/s; cov=np.linalg.inv((A*W[:,None]).T@(A*W[:,None]))
print('extra',extra,'b',b,'sd b',np.sqrt(np.diag(cov)))
zx=pd.read_csv(d+'zona_x.csv').id.tolist()
out_y={};out_sd={}
for k in zx:
    row=r.loc[[k]]
    a=np.append(cols(row,form)[0],0.0)
    mu=a@b; vm=a@cov@a+extra**2
    src='model'
    if not np.isnan(r.loc[k,'P']):
        # P observation: log(P/E) = mu_true + offset ; treat offset as estimated (b[-1]); here assume P unbiased -> use offset 0? use fitted offset
        lp=np.log(r.loc[k,'P']/r.loc[k,'E'])-b[-1]; vp=.02**2+cov[-1,-1]
        w=(1/vm)/(1/vm+1/vp); mu=w*mu+(1-w)*lp; vm=1/(1/vm+1/vp); src=f'comb w_model={w:.2f}'
    E=r.loc[k,'E']; D=E*np.exp(mu)*np.exp(vm/2)
    sdD=D*np.sqrt(vm)
    Y=E+D; sd=np.sqrt((0.004*Y)**2+sdD**2)  # E err applies to both parts approx
    out_y[k]=round(float(Y),1); out_sd[k]=round(float(sd),1)
    print(k,E,round(D),round(Y),round(sd),round(sd/Y*100,2),src, 'P',r.loc[k,'P'])
json.dump({'y':out_y,'sd':out_sd,'nota':"Amplia = estricta + autoconsumo. Modelé log(D/E), D=H-E en las 25 regiones con hogares, como a+b·frac_rural+c·ingreso (MCP ponderado por errores), usando también el padrón como observación de D (con offset de escala estimado ≈-1%, i.e. padrón ≈ insesgado). En regiones de zona X con padrón combiné padrón y modelo por precisión. y=E+D; sd incluye error de E, de parámetros, varianza de modelo extra (chi2/dof=1) y del padrón."},open(d+'resp1.json','w'),ensure_ascii=False)
