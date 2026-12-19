import pickle,numpy as np
groups,F=pickle.load(open('F.pkl','rb'))
T=np.vstack([F['both'],F['E1only']])
for idx,n in [(5,'cn1'),(0,'cnH'),(10,'cnB')]:
    print(n)
    for k,X in [('true',T),('E2only',F['E2only']),('neither',F['neither']),('random',F['random'])]:
        h=np.bincount(np.minimum(X[:,idx].astype(int),8),minlength=9)/len(X)
        print(f'{k:8s}',' '.join(f'{x:.3f}' for x in h))
