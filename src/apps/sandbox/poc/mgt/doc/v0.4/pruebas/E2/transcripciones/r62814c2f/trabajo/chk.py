import pickle,numpy as np,sys
exec(open('post.py').read().split("# E2only")[0].replace("X=pickle.load(open('Xcf.pkl','rb'))","X=pickle.load(open(sys.argv[1],'rb'))"))
for nm,Tr in [('both',X['both']),('E1only',X['E1only'])]:
    a,b=cv(Tr,X['E2only']);print(sys.argv[1],nm,np.round(piest(a,b),3))
a,b=cv(X['both'],X['E1only']);r=rankdata(np.r_[a,b]);print('auc both vs E1only',(r[len(a):].sum()-len(b)*(len(b)+1)/2)/(len(a)*len(b)))
