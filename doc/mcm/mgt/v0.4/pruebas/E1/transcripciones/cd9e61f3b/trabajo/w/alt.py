exec(open('joint.py').read().split('for n in')[0])
from scipy.special import erf
def mk(g):
    # y = b L^be * g(u), u=(L/Lc)^(al-be); small: g(u)~u -> b Lc^-(al-be) L^al
    def F(p,L):
        lb,al,be,llc=p
        u=np.exp((al-be)*(np.log(L)-llc))
        return lb+be*np.log(L)+np.log(g(u))
    return F
forms={'1-exp':lambda u:-np.expm1(-u),'tanh':np.tanh,'erf':lambda u:erf(u*np.sqrt(np.pi)/2),'u/sqrt(1+u2)':lambda u:u/np.sqrt(1+u*u),'atan':lambda u:np.arctan(u*np.pi/2)*2/np.pi}
for k,g in forms.items():
    F=mk(g);best=None
    for llc in np.linspace(2,7,11):
        s=least_squares(lambda p:np.log(y)-F(p,L),[4,1.7,1.0,llc])
        if best is None or s.cost<best.cost: best=s
    s=best;chi=np.sum((s.fun/0.005)**2)
    print(k,np.round(s.x,3),'Lc=%.1f'%np.exp(s.x[3]),'chi2=%.1f A%.1f B%.1f'%(chi,np.sum((s.fun[:13]/.005)**2),np.sum((s.fun[13:]/.005)**2)),np.round(np.exp(F(s.x,Z)),0))
