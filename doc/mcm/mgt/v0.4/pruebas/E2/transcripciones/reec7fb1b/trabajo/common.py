d1=pd.read_csv('estudio1_diseno.csv'); d2=pd.read_csv('estudio2_diseno.csv')
r1=pd.read_csv('estudio1_resultados_por_edad.csv'); r2=pd.read_csv('estudio2_resultados_por_severidad.csv')
pop=pd.read_csv('poblaciones_objetivo.csv')
ages=['joven','media','mayor']; sevs=['leve','grave']
cells=[(a,s) for a in ages for s in sevs]
def n(d,a,s,t): return d[(d.edad==a)&(d.severidad==s)&(d.tratamiento==t)].n.iloc[0]
def getobs(t):
    obs=[]
    for a in ages:
        w=np.array([n(d1,a,s,t) if aa==a else 0 for (aa,s) in cells],float)
        row=r1[(r1.edad==a)&(r1.tratamiento==t)].iloc[0]; obs.append((w,row.n,row.recuperados))
    for s in sevs:
        w=np.array([n(d2,aa,s,t) if ss==s else 0 for (aa,ss) in cells],float)
        row=r2[(r2.severidad==s)&(r2.tratamiento==t)].iloc[0]; obs.append((w,row.n,row.recuperados))
    return obs
def popW():
    return np.array([[g[(g.edad==a)&(g.severidad==s)].proporcion.iloc[0] for a,s in cells] for P,g in pop.groupby('poblacion')])
