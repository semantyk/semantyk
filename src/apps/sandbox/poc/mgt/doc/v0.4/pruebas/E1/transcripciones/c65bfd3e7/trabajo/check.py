import numpy as np, sys
def load(fn):
    return np.loadtxt(fn)
def polys(A):
    P=[]
    for x,y,t in A:
        c,s=np.cos(t),np.sin(t)
        P.append(np.array([[x+dx*c-dy*s,y+dx*s+dy*c] for dx,dy in ((.5,.5),(-.5,.5),(-.5,-.5),(.5,-.5))]))
    return P
def sep(P,Q):
    best=-1e9
    for R in (P,Q):
        for k in range(2):
            e=R[k+1]-R[k]; n=np.array([-e[1],e[0]]); n/=np.linalg.norm(n)
            a=P@n; b=Q@n
            best=max(best,max(a.min()-b.max(),b.min()-a.max()))
    return best  # >= -tol means separated
def check(A):
    P=polys(A)
    allv=np.vstack(P)
    s=allv.max(); mn=allv.min()
    worst=1e9
    for i in range(len(P)):
        for j in range(i+1,len(P)):
            worst=min(worst,sep(P[i],P[j]))
    return s,mn,worst
if __name__=='__main__':
    A=load(sys.argv[1]); print(len(A),check(A))
