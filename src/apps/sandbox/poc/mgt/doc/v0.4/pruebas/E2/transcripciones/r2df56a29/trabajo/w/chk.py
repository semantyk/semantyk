import pandas as pd
df=pd.read_pickle('pairs5.pkl')
B=pd.read_csv('../registro_B.csv',dtype=str)
A=pd.read_csv('../registro_A.csv',dtype=str)
df['lote']=B.lote.values[df.j]
strong=df[(df.sp>=2.5)&(df.sm>=2.5)&(df.sn>=3)]
print(pd.crosstab(strong.lote,strong.ds))
print(pd.crosstab(df[df.tot>=6].lote,df[df.tot>=6].ds))
print(pd.crosstab(df[df.tot>=6].lote,df[df.tot>=6].mu))
