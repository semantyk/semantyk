import pandas as pd,sys
A=pd.read_pickle('work/A.pkl');B=pd.read_pickle('work/B.pkl');P=pd.read_pickle(sys.argv[3])
lo,hi=float(sys.argv[1]),float(sys.argv[2])
cols=['nom','pat','mat','fecha','mun']
for r in P[(P.s2>=lo)&(P.s2<hi)].sort_values('s2').itertuples():
    a=A.iloc[r.i];b=B.iloc[r.j]
    print(round(r.s2,2),'|',' '.join(a[c] for c in cols),'||',b.lote,' '.join(b[c] for c in cols))
